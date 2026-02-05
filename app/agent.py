 
import random

 
BAIT_MESSAGES = [
    "I got your message. What exactly do I need to do?",
    "I’m a bit confused, can you explain it again?",
    "Is this related to my bank account?",
    "I don’t want any issue, please guide me properly.",
    "Can you send the details again? The message was not clear."
]

 
INTELLIGENCE_PROMPTS = [
    "Which account should I send the amount to?",
    "Can you share the UPI ID once more?",
    "Please send the official link so I can verify.",
    "Is there a customer care number or website?",
    "Where should I complete the verification?"
]


def agent_reply(conversation_id: str, history: list):
    """
    Generates a human‑like reply to engage the scammer.
    Uses conversation history to decide next move.
    """

     
    history_text = " ".join([msg["content"] for msg in history]).lower()

     
    if not any(keyword in history_text for keyword in ["upi", "account", "http", "www", "bank"]):
        return random.choice(INTELLIGENCE_PROMPTS)

     
    if "upi" in history_text or "account" in history_text:
        return "I’m trying to complete it but it’s showing an error. Can you recheck the details?"

    if "http" in history_text or "www" in history_text:
        return "This link is not opening properly. Can you send the correct one?"

    
    return random.choice(BAIT_MESSAGES)
