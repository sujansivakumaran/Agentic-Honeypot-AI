import random
from datetime import datetime

 
SCAM_MESSAGES = [
    "Your bank account is blocked. Click this link http://fakebank.com",
    "Urgent! Send OTP to verify account",
    "You won lottery send 5000 processing fee",
    "Update KYC immediately or account suspended",
    "Send money to this UPI: scammer@upi",
    "Your ATM card blocked. Share details now",
    "Transfer 10000 to this account 987654321012",
    "Click www.fakekyc.com to update PAN"
]

def generate_mock_message():
    return {
        "conversation_id": f"mock_{random.randint(1000,9999)}",
        "message": random.choice(SCAM_MESSAGES),
        "timestamp": datetime.utcnow().isoformat()
    }
