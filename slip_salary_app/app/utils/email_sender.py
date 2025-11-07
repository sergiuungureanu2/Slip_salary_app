import smtplib
from email.message import EmailMessage
import os

def send_email_with_attachment(to_email: str, subject: str, body: str, attachment_path: str):
    email_address = os.getenv("SMTP_EMAIL")
    email_password = os.getenv("SMTP_PASSWORD")

    if not os.path.exists(attachment_path):
        raise FileNotFoundError(f"Attachment not found: {attachment_path}")

    msg = EmailMessage()
    msg["Subject"] = subject
    msg["From"] = email_address
    msg["To"] = to_email
    msg.set_content(body)

    with open(attachment_path, "rb") as f:
        msg.add_attachment(f.read(), maintype="application", subtype="octet-stream", filename=os.path.basename(attachment_path))

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login(email_address, email_password)
        smtp.send_message(msg)
