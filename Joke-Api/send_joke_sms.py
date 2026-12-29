import os

import requests
from kavenegar import KavenegarAPI


response = requests.get("https://icanhazdadjoke.com/slack", timeout=10)
response.raise_for_status()
data = response.json()
joke = data["attachments"][0]["text"]

api = KavenegarAPI(os.environ["KAVENEGAR_API_KEY"])
params = {
    "sender": os.environ["KAVENEGAR_SENDER"],
    "receptor": os.environ["SMS_RECEPTOR"],
    "message": joke,
}
api.sms_send(params)

print("Payam ba movafaqiyat ersal shod!")
