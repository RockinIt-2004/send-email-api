import json
import os
import smtplib
from email.mime.text import MIMEText
from dotenv import load_dotenv

# Load .env when running locally
load_dotenv()

def send_email(event, context):
    try:
        body = json.loads(event.get("body", "{}"))
        receiver_email = body.get("receiver_email")
        subject = body.get("subject")
        body_text = body.get("body_text")

        if not receiver_email or not subject or not body_text:
            return {"statusCode": 400, "body": json.dumps({"error": "Missing required fields"})}

        msg = MIMEText(body_text)
        msg["Subject"] = subject
        msg["From"] = os.environ["GMAIL_USER"]
        msg["To"] = receiver_email

        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(os.environ["GMAIL_USER"], os.environ["GMAIL_PASS"])
            server.sendmail(os.environ["GMAIL_USER"], [receiver_email], msg.as_string())

        return {"statusCode": 200, "body": json.dumps({"message": "Email sent successfully"})}

    except smtplib.SMTPRecipientsRefused:
        return {"statusCode": 400, "body": json.dumps({"error": "Invalid recipient email"})}
    except Exception as e:
        return {"statusCode": 500, "body": json.dumps({"error": str(e)})}
