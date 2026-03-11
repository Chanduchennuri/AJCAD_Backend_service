import os
import requests
from dotenv import load_dotenv

load_dotenv()

BREVO_API_KEY = os.getenv("BREVO_API_KEY")
SENDER_EMAIL = os.getenv("SENDER_EMAIL")
DEVELOPER_EMAIL = os.getenv("DEVELOPER_EMAIL")

BREVO_URL = "https://api.brevo.com/v3/smtp/email"


def send_email(to_email, subject, html):

    headers = {
        "accept": "application/json",
        "api-key": BREVO_API_KEY,
        "content-type": "application/json"
    }

    payload = {
        "sender": {"email": SENDER_EMAIL},
        "to": [{"email": to_email}],
        "subject": subject,
        "htmlContent": html
    }

    response = requests.post(BREVO_URL, json=payload, headers=headers)
    print("Brevo status:", response.status_code)
    print("Brevo response:", response.text)

    return response.status_code
    