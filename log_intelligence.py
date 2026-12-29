import requests
import json

WEBHOOK_URL = "https://cyberguardianai.app.n8n.cloud/webhook/2ba262a4-0171" \
"-424d-8f90-3e134f557ec9log-intelligence"

def analyze_logs(logs):
    try:
        response = requests.post(
            WEBHOOK_URL,
            json={"logs": logs},
            timeout=60
        )

        print("Status Code:", response.status_code)
        response.raise_for_status()

        result = response.json()
        print(json.dumps(result, indent=4))

        return result

    except requests.exceptions.RequestException as error:
        print("Webhook Error:", error)
        return None


sample_logs = [
    {
        "timestamp": "2026-12-27T10:00:00Z",
        "username": "admin",
        "event_type": "login",
        "status": "failed",
        "source_ip": "192.168.1.10",
        "message": "Failed login"
    }
]

if __name__ == "__main__":
    analyze_logs(sample_logs)