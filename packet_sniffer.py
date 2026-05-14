from scapy.all import sniff, IP, TCP, UDP
from datetime import datetime
import json
import os

ALERT_FILE = "alerts.json"

def save_alert(alert):
    if not os.path.exists(ALERT_FILE):
        with open(ALERT_FILE, "w") as f:
            json.dump([], f)

    with open(ALERT_FILE, "r") as f:
        data = json.load(f)

    data.append(alert)

    with open(ALERT_FILE, "w") as f:
        json.dump(data, f, indent=4)

def process_packet(packet):
    if IP in packet:
        src = packet[IP].src
        dst = packet[IP].dst
        proto = "OTHER"
        port = "N/A"

        if TCP in packet:
            proto = "TCP"
            port = packet[TCP].dport
        elif UDP in packet:
            proto = "UDP"
            port = packet[UDP].dport

        alert = {
            "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "source_ip": src,
            "destination_ip": dst,
            "protocol": proto,
            "destination_port": port,
            "status": "Captured"
        }

        save_alert(alert)

def start_sniffing():
    sniff(prn=process_packet, store=False, count=20)