"""The Twilio SMS service modle"""

import os
from twilio.rest import Client
from twilio.base.exceptions import TwilioRestException
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


def get_twilio_client():
    """Initializes and returns the Twilio client."""
    account_sid = os.getenv("TWILIO_ACCOUNT_SID")
    auth_token = os.getenv("TWILIO_AUTH_TOKEN")

    if not account_sid or not auth_token:
        return None
    return Client(account_sid, auth_token)


def send_text_messages(client, numbers, message_body, from_number):
    """Loops through numbers and sends the SMS."""
    for number in numbers:
        try:
            # Renamed result to 'response' to avoid shadowing the 'message_body' variable
            response = client.messages.create(
                body=message_body, from_=from_number, to=number
            )
            print(f"Message sent to {number}: SID {response.sid}")
        except TwilioRestException as e:
            print(f"Twilio Error sending to {number}: {e.msg}")
        except Exception as e:
            print(f"Unexpected error for {number}: {e}")


def main():
    """The main function"""
    # 1. Fetch configuration from .env
    from_number = os.getenv("TWILIO_PHONE_NUMBER")
    raw_numbers = os.getenv("TWILIO_RECIPIENTS", "")

    # 2. Parse the phone numbers into a list
    phone_numbers = [n.strip() for n in raw_numbers.split(",") if n.strip()]

    # 3. Validation
    client = get_twilio_client()
    if not client or not from_number:
        print("Error: Missing Twilio credentials or phone number in .env")
        return

    if not phone_numbers:
        print("Error: No recipient phone numbers found in .env")
        return

    # 4. Execute
    message_text = "Hello! This is a refined test message from your Python script."
    print(f"Starting bulk SMS to {len(phone_numbers)} recipients...")

    send_text_messages(client, phone_numbers, message_text, from_number)


if __name__ == "__main__":
    main()
