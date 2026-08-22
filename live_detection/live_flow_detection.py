from scapy.all import sniff, IP, TCP, UDP
from collections import defaultdict
from datetime import datetime
import joblib
import pandas as pd
import os


# ==========================================
# CyberShield Live AI Detection
# ==========================================

print("====================================")
print(" CyberShield Live AI Detection")
print("====================================")


# ==========================================
# File paths
# ==========================================

MODEL_PATH = os.path.join("..", "cybershield_model.pkl")
DATASET_PATH = os.path.join("..", "X.csv")
LOG_PATH = os.path.join("..", "live_traffic.csv")


# ==========================================
# Load AI model and feature columns
# ==========================================

model = joblib.load(MODEL_PATH)

X_columns = pd.read_csv(
    DATASET_PATH,
    nrows=0
).columns.tolist()


print("Random Forest Model : LOADED")
print("Model Features      :", model.n_features_in_)
print("Dataset Features    :", len(X_columns))


# ==========================================
# Check model compatibility
# ==========================================

if model.n_features_in_ != len(X_columns):
    raise ValueError(
        "Model and dataset feature count do not match!"
    )


print("Feature Check        : PASSED")


# ==========================================
# Live traffic log
# ==========================================

if not os.path.exists(LOG_PATH):

    pd.DataFrame(columns=[
        "time",
        "source",
        "destination",
        "protocol",
        "source_port",
        "destination_port",
        "packets",
        "bytes",
        "duration",
        "prediction",
        "attack_probability"
    ]).to_csv(
        LOG_PATH,
        index=False
    )


# ==========================================
# Flow storage
# ==========================================

flows = defaultdict(lambda: {
    "packets": 0,
    "bytes": 0,
    "start": None,
    "last": None
})


# ==========================================
# Feature creation
# ==========================================

def make_features(flow, protocol, service, flag):

    # Start with all 122 features as zero
    f = {
        col: 0
        for col in X_columns
    }

    # Calculate duration
    duration = 0.0

    if flow["start"] and flow["last"]:

        duration = (
            flow["last"] - flow["start"]
        ).total_seconds()


    # ======================================
    # Basic KDD-style numerical features
    # ======================================

    basic = {

        "0": duration,

        "4": flow["bytes"],

        "5": 0,
        "6": 0,
        "7": 0,
        "8": 0,
        "9": 0,
        "10": 0,
        "11": 0,
        "12": 0,
        "13": 0,
        "14": 0,
        "15": 0,
        "16": 0,
        "17": 0,
        "18": 0,
        "19": 0,
        "20": 0,
        "21": 0,

        "22": flow["packets"],
        "23": flow["packets"],

        "24": 0,
        "25": 0,
        "26": 0,
        "27": 0,

        "28": 1,

        "29": 0,
        "30": 0,

        "31": flow["packets"],
        "32": flow["packets"],

        "33": 1.0,

        "34": 0,

        "35": 1.0,

        "36": 0,
        "37": 0,
        "38": 0,
        "39": 0,
        "40": 0
    }


    # Put numerical features into feature dictionary
    for key, value in basic.items():

        if key in f:
            f[key] = value


    # ======================================
    # Protocol one-hot encoding
    # ======================================

    proto_col = "1_" + protocol.lower()

    if proto_col in f:
        f[proto_col] = 1


    # ======================================
    # Service one-hot encoding
    # ======================================

    service_col = "2_" + service

    if service_col in f:

        f[service_col] = 1

    elif "2_other" in f:

        f["2_other"] = 1


    # ======================================
    # TCP flag one-hot encoding
    # ======================================

    flag_col = "3_" + flag

    if flag_col in f:
        f[flag_col] = 1


    # ======================================
    # Return DataFrame in exact model order
    # ======================================

    return pd.DataFrame(
        [[f[col] for col in X_columns]],
        columns=X_columns
    )


# ==========================================
# Save detection result to CSV
# ==========================================

def save_detection(
    src,
    dst,
    protocol,
    sport,
    dport,
    packets,
    bytes_count,
    duration,
    result,
    probability
):

    row = pd.DataFrame([{

        "time": datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        ),

        "source": src,

        "destination": dst,

        "protocol": protocol,

        "source_port": sport,

        "destination_port": dport,

        "packets": packets,

        "bytes": bytes_count,

        "duration": round(
            duration,
            2
        ),

        "prediction": result,

        "attack_probability": round(
            probability,
            2
        )
    }])


    row.to_csv(
        LOG_PATH,
        mode="a",
        header=False,
        index=False
    )


# ==========================================
# Packet processing
# ==========================================

def packet_callback(packet):

    try:

        # Ignore non-IP packets
        if IP not in packet:
            return


        # ==================================
        # IP information
        # ==================================

        src = packet[IP].src
        dst = packet[IP].dst


        # ==================================
        # TCP
        # ==================================

        if TCP in packet:

            protocol = "TCP"

            sport = packet[TCP].sport
            dport = packet[TCP].dport


            if packet[TCP].flags.S:

                flag = "S0"

            elif packet[TCP].flags.R:

                flag = "REJ"

            elif packet[TCP].flags.F:

                flag = "SF"

            else:

                flag = "SF"


        # ==================================
        # UDP
        # ==================================

        elif UDP in packet:

            protocol = "UDP"

            sport = packet[UDP].sport
            dport = packet[UDP].dport

            flag = "SF"


        # ==================================
        # ICMP / Other IP
        # ==================================

        else:

            protocol = "ICMP"

            sport = 0
            dport = 0

            flag = "SF"


        # ==================================
        # Map destination port to service
        # ==================================

        if dport == 80:

            service = "http"

        elif dport == 443:

            service = "http_443"

        elif dport == 21:

            service = "ftp"

        elif dport == 22:

            service = "ssh"

        elif dport == 25:

            service = "smtp"

        elif dport == 53:

            service = "domain_u"

        elif dport == 23:

            service = "telnet"

        else:

            service = "other"


        # ==================================
        # Flow identifier
        # ==================================

        key = (
            src,
            dst,
            sport,
            dport,
            protocol
        )


        # ==================================
        # Update flow information
        # ==================================

        now = datetime.now()


        if flows[key]["start"] is None:

            flows[key]["start"] = now


        flows[key]["packets"] += 1

        flows[key]["bytes"] += len(packet)

        flows[key]["last"] = now


        # ==================================
        # Calculate duration
        # ==================================

        duration = (
            flows[key]["last"]
            -
            flows[key]["start"]
        ).total_seconds()


        # ==================================
        # Create AI features
        # ==================================

        X_live = make_features(
            flows[key],
            protocol,
            service,
            flag
        )


        # ==================================
        # AI prediction
        # ==================================

        prediction = model.predict(
            X_live
        )[0]


        probability = (
            model.predict_proba(
                X_live
            )[0][1]
            * 100
        )


        # ==================================
        # Result
        # ==================================

        result = (
            "ATTACK"
            if prediction == 1
            else "NORMAL"
        )


        # ==================================
        # Save detection
        # ==================================

        save_detection(

            src,

            dst,

            protocol,

            sport,

            dport,

            flows[key]["packets"],

            flows[key]["bytes"],

            duration,

            result,

            probability
        )


        # ==================================
        # Console output
        # ==================================

        print("------------------------------------")

        print("LIVE NETWORK FLOW")

        print("Source       :", src)

        print("Destination  :", dst)

        print("Protocol     :", protocol)

        print("Source Port  :", sport)

        print("Dest Port    :", dport)

        print(
            "Packets      :",
            flows[key]["packets"]
        )

        print(
            "Bytes        :",
            flows[key]["bytes"]
        )

        print(
            "Duration     :",
            round(duration, 2),
            "seconds"
        )

        print("------------------------------------")

        print(
            "AI PREDICTION:",
            result
        )

        print(
            "Attack Probability:",
            round(
                probability,
                2
            ),
            "%"
        )

        print("------------------------------------")


    except Exception as e:

        print(
            "Prediction error:",
            e
        )


# ==========================================
# Start live packet capture
# ==========================================

print("Listening for live traffic...")
print("Press CTRL+C to stop.\n")


try:

    sniff(
        prn=packet_callback,
        store=False
    )

except KeyboardInterrupt:

    print("\n")
    print("====================================")
    print(" CyberShield Detection Stopped")
    print("====================================")