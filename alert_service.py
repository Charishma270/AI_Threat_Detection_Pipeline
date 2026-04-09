import requests
import datetime

SERVER_URL = "http://localhost:5000/alert"  # change if needed


def calculate_severity(threat_votes):
    if threat_votes >= 3:
        return "CRITICAL"
    elif threat_votes == 2:
        return "HIGH"
    elif threat_votes == 1:
        return "MODERATE"
    else:
        return "LOW"


def send_alert(threat_votes, source="AI Threat Detection"):

    payload = {
        "timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "threat_votes": threat_votes,
        "severity": calculate_severity(threat_votes),
        "source": source
    }

    try:
        response = requests.post(SERVER_URL, json=payload, timeout=3)
        print("Alert sent:", response.status_code)
    except Exception as e:
        print("Alert failed:", e)