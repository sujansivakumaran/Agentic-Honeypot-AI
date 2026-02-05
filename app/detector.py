
import re
from app.config import SCAM_CONFIDENCE_THRESHOLD

 
SCAM_KEYWORDS = [
    "bank account",
    "account blocked",
    "verify your account",
    "urgent",
    "click here",
    "free money",
    "lottery",
    "won prize",
    "kyc",
    "upi",
    "otp",
    "suspended",
    "limited time",
    "update your details"
]

PHISHING_PATTERNS = [
    r"http[s]?://",          
    r"www\.",                
    r"\b\d{10,16}\b",         
    r"\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b"
]


def detect_scam(message: str):
    """
    Detects whether a message is a scam.
    Returns:
        scam_detected (bool)
        scam_type (str)
        confidence_score (float)
    """

    message_lower = message.lower()
    score = 0.0
    reasons = []

    
    for keyword in SCAM_KEYWORDS:
        if keyword in message_lower:
            score += 0.1
            reasons.append(keyword)

     
    for pattern in PHISHING_PATTERNS:
        if re.search(pattern, message, re.IGNORECASE):
            score += 0.2
            reasons.append("pattern_match")

     
    confidence_score = min(score, 1.0)

    scam_detected = confidence_score >= SCAM_CONFIDENCE_THRESHOLD

    if scam_detected:
        scam_type = "financial_scam"
    else:
        scam_type = "none"

    return scam_detected, scam_type, confidence_score
