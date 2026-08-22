from scapy.all import sniff, IP, TCP, UDP
from collections import defaultdict
from datetime import datetime
import os

print("====================================")
print(" CyberShield Live Flow Detection")
print("====================================")
print("Collecting live network traffic...")
print("Press CTRL+C to stop.\n")

flows = defaultdict(lambda: {
    "packets": 0,
    "bytes": 0,
    "start": None,
    "last": None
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
    flows[key]["last"] = now

    duration = (
        flows[key]["last"] - flows[key]["start"]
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
    print("Status       : LIVE TRAFFIC")
    print("------------------------------------")


sniff(
    prn=packet_callback,
    store=False
)