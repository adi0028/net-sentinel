from flask import Flask, render_template
from packet_sniffer import start_sniffing
from vuln_checker import run_bandit_scan
from alert_engine import load_alerts
import threading

app = Flask(__name__)

@app.route("/")
def dashboard():
    alerts = load_alerts()
    return render_template("dashboard.html", alerts=alerts)

@app.route("/start-sniff")
def start_sniff():
    thread = threading.Thread(target=start_sniffing)
    thread.start()
    return "Packet sniffing started. Open dashboard again."

@app.route("/scan-vuln")
def scan_vuln():
    result = run_bandit_scan()
    return f"<pre>{result}</pre>"

if __name__ == "__main__":
    app.run(debug=True)