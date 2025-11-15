from twilio.rest import Client
from config import TWILIO_SID, TWILIO_AUTH, TWILIO_PHONE, FARMER_PHONE

def send_alert(animal):
    client = Client(TWILIO_SID, TWILIO_AUTH)
    msg = f"⚠️ ALERT: {animal} detected in your farm! Check immediately."
    message = client.messages.create(
        body=msg,
        from_=TWILIO_PHONE,
        to=FARMER_PHONE
    )
    print(f"📨 SMS sent: {message.sid}")
