import requests
import os

SLACK_WEBHOOK_URL = os.getenv("SLACK_WEBHOOK_URL")

def send_slack_notification(message, level="info"):
    color_map = {
        "success": "good",
        "error": "danger",
        "warning": "warning",
        "info": "#439FE0"
    }

    payload = {
        "attachments": [
            {
                "color": color_map.get(level, "#439FE0"),
                "text": message
            }
        ]
    }

    response = requests.post(SLACK_WEBHOOK_URL, json=payload)
    response.raise_for_status()