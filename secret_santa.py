# type: ignore
from dotenv import load_dotenv
import os
import random
import smtplib
import ssl
from email.message import EmailMessage

load_dotenv()

SENDER_EMAIL = os.getenv("SENDER_EMAIL")
PASSWORD = os.getenv("PASSWORD")


# List of participants with emails
participants = {
    "Paveethaa": "paveethaaauthi@gmail.com",
    "Pooja": "paveethaa298@gmail.com",
    "Puppy": "Padmashreeauthi@gmail.com",
    "Geetha": "geetha631967@gmail.com"
}

names = list(participants.keys())
receivers = names.copy()


while True:
    random.shuffle(receivers)
    if all(giver != receiver for giver, receiver in zip(names, receivers)):
        break

pairs = dict(zip(names, receivers))


print("🎄 Secret Santa Pairings:")
for giver, receiver in pairs.items():
    print(f"{giver} → {receiver}")
print("\n")

# Email sending function (with EmailMessage)
def send_email(sender, receiver_email, recipient_name):
    msg = EmailMessage()
    msg["From"] = sender
    msg["To"] = receiver_email
    msg["Subject"] = "Your Secret Santa Match 🎅"

    msg.set_content(
        f"Hi! Your Secret Santa is: {recipient_name} 🎄\n"
        "Remember to stay within the gift budget and have fun!"
    )

    context = ssl.create_default_context()

    with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=context) as server:
        server.login(sender, PASSWORD)
        server.send_message(msg)


# --- Send all emails ---
for giver, receiver in pairs.items():
    send_email(SENDER_EMAIL, participants[giver], receiver)

print("✅ All Secret Santa emails sent successfully!")

