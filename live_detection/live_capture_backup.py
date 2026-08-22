from scapy.all import sniff, IP, TCP, UDP
import joblib
import pandas as pd
import os

print("====================================")
print(" CyberShield Live Threat Detection")
print("====================================")

# Load trained Random Forest model
MODEL_PATH = os.path.join(
    "..",
    "cybershield_final_model.pkl"
)

model = joblib.load(MODEL_PATH)

print("Random Forest Model: LOADED")
print("Listening for live network packets...")
print("Press CTRL+C to stop.\n")


def packet_callback(packet):

    try:

        # Only process IP packets
        if IP not in packet:
            return

        src_ip = packet[IP].src
        dst_ip = packet[IP].dst

        packet_length = len(packet)

        # Protocol detection
        if TCP in packet:
            protocol = "TCP"
            src_port = packet[TCP].sport
            dst_port = packet[TCP].dport

        elif UDP in packet:
            protocol = "UDP"
            src_port = packet[UDP].sport
            dst_port = packet[UDP].dport

        else:
            protocol = "OTHER"
            src_port = 0
            dst_port = 0

        print("------------------------------------")
        print("LIVE PACKET")
        print("Source      :", src_ip)
        print("Destination :", dst_ip)
        print("Protocol    :", protocol)
        print("Source Port :", src_port)
        print("Dest Port   :", dst_port)
        print("Packet Size :", packet_length)

        print("Prediction  : LIVE CAPTURE")

        print("------------------------------------")

    except Exception as e:

        print("Packet processing error:", e)


sniff(
    prn=packet_callback,
    store=False
)