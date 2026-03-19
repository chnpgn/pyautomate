"""The email sending module"""

import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


def get_recipients():
    """The email recepients function"""
    # Fetch the string from .env
    raw_recipients = os.getenv("SMTP_RECIPIENTS", "")

    # If the string is empty, return an empty list
    if not raw_recipients:
        return []

    # Split by comma and strip any accidental whitespace
    recipient_list = [email.strip() for email in raw_recipients.split(",")]
    return recipient_list


def send_bulk_email(subject, body, recipients):
    """Connects to SMTP once and sends emails to all recipients."""

    # 1. Load credentials
    smtp_server = os.getenv("SMTP_SERVER")
    smtp_port = int(os.getenv("SMTP_PORT", "587"))
    sender_email = os.getenv("SMTP_EMAIL")
    password = os.getenv("SMTP_PASSWORD")

    if not all([smtp_server, sender_email, password]):
        print("Error: Missing environment variables in .env file.")
        return

    # 2. Setup the base message (headers that don't change)
    msg = MIMEMultipart()
    msg["From"] = sender_email
    msg["Subject"] = subject
    msg.attach(MIMEText(body, "html"))

    try:
        # 3. Establish one single connection for all emails
        print(f"Connecting to {smtp_server}...")
        server = smtplib.SMTP(smtp_server, smtp_port, timeout=15)
        server.starttls()  # Secure the connection
        server.login(sender_email, password)

        # 4. Loop through recipients
        for recipient in recipients:
            # Clean up 'To' header from previous iteration
            del msg["To"]
            msg["To"] = recipient

            server.send_message(msg)
            print(f"Successfully sent to: {recipient}")

        # 5. Close connection AFTER the loop finishes
        server.quit()
        print("\nAll tasks complete. Connection closed.")

    except smtplib.SMTPAuthenticationError:
        print("Authentication failed! Check your App Password and Email.")
    except Exception as e:
        print(f"An error occurred: {e}")


def main():
    """The main function"""
    recipients = get_recipients()

    if not recipients:
        print("No recipients found in .env!")
        return

    subject = "Python Automation Test"
    body = """
        <div style="font:14pt Arial, Helvetica, sans-serif; color:#333;">
        <h1>Hello!</h1>
        <p>This is a <b>test email</b> sent from a Python script.
        Thank you for your attention! Visit our
        <a href="https://ytilaer.co">website</a> for more details.</p>
        <p>Best regards,<br>Py Coder!!!</p>
        </div>
        """

    send_bulk_email(subject, body, recipients)


if __name__ == "__main__":
    main()
