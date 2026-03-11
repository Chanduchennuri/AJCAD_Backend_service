import requests

url = "https://api.brevo.com/v3/smtp/email"

headers = {
 "accept": "application/json",
 "api-key": "",
 "content-type": "application/json"
}

data = {
 "sender": {"email": "example@gmail.com"},
 "to":[{"email":"example@781@gmail.com"}],
 "subject":"Test Email",
 "htmlContent":"Hello from Brevo API"
}

response = requests.post(url, json=data, headers=headers)

print(response.status_code)
print(response.text)