import json
import os

ALERT_FILE = "alerts.json"

def load_alerts():
    if not os.path.exists(ALERT_FILE):
        return []

    with open(ALERT_FILE, "r") as f:
        return json.load(f)