# NetSentinel

NetSentinel is a beginner-friendly cybersecurity project built with Python and Flask. It monitors network traffic, performs vulnerability scanning, and displays alerts through a simple dashboard.

## Features

- Live packet capture using Scapy
- Vulnerability scanning using Bandit
- Alert display on dashboard
- Simple Flask-based web interface

## Tech Stack

- Python
- Flask
- Scapy
- Bandit
- HTML/CSS

## Project Structure

```bash
net-sentinel/
│── app.py
│── packet_sniffer.py
│── vuln_checker.py
│── README.md
│── .gitignore
│── templates/
│   └── dashboard.html
│── static/
│   └── style.css
```

## How to Run

1. Clone the repository
2. Create a virtual environment
3. Install dependencies
4. Run the Flask app

```bash
pip install -r requirements.txt
python app.py
```

## Usage

- Open the dashboard in browser
- Start packet capture
- Run vulnerability scan
- View alerts on the dashboard

## Disclaimer

This project is built for educational and authorized lab use only. Do not use it against systems or networks without permission.