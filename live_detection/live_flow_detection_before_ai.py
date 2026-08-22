from scapy.all import sniff, IP, TCP, UDP
from collections import defaultdict
from datetime import datetime
import joblib
import pandas as pd
import os

print("====================================")
print(" CyberShield Live Threat Detection")
print("====================================")

MODEL_PATH = os.path.join("..", "cybershield_final_model.pkl")
DATASET_PATH = os.path.join("..", "X.csv")

model = joblib.load(MODEL_PATH)
dataset = pd.read_csv(DATASET_PATH)

print("Random Forest Model : LOADED")
print("Model Features      :", model.n_features_in_)
print("Dataset Features    :", dataset.shape[1])
print("Listening for live traffic...")
print("Press CTRL+C to stop.\n")

flows = defaultdict(lambda: {
    "packets": 0,
    "bytes": 0,
    "start": None
})


def packet_callback(packet):

    if IP not in packet:
        return

    src = packet[IP].src
    dst = packet[IP].dst

    if TCP in packet:
        protocol = "TCP"
        sport = packet[TCP].sport
        dport = packet[TCP].dport
    elif UDP in packet:
        protocol = "UDP"
        sport = packet[UDP].sport
        dport = packet[UDP].dport
    else:
        protocol = "OTHER"
        sport = 0
        dport = 0

    key = (src, dst, sport, dport, protocol)

    now = datetime.now()

    if flows[key]["start"] is None:
        flows[key]["start"] = now

    flows[key]["packets"] += 1
    flows[key]["bytes"] += len(packet)

    duration = (
        now - flows[key]["start"]
    ).total_seconds()

    print("------------------------------------")
    print("LIVE NETWORK FLOW")
    print("Source       :", src)
    print("Destination  :", dst)
    print("Protocol     :", protocol)
    print("Source Port  :", sport)
    print("Dest Port    :", dport)
    print("Packets      :", flows[key]["packets"])
    print("Bytes        :", flows[key]["bytes"])
    print("Duration     :", round(duration, 2), "seconds")

    # IMPORTANT:
    # Live packet fields are not the same as the
    # 122 KDD features used by the trained model.
    # Therefore we do NOT feed fake features to the model.

    print("Status       : LIVE TRAFFIC")
    print("AI Prediction: PENDING FEATURE EXTRACTION")
    print("------------------------------------")


try:
    sniff(
        prn=packet_callback,
        store=False
    )

except KeyboardInterrupt:
    print("\n====================================")
    print(" Live detection stopped")
    print("====================================")