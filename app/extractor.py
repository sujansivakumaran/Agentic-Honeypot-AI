 
import re

 
UPI_PATTERN = r"\b[a-zA-Z0-9.\-_]{2,}@[a-zA-Z]{2,}\b"
BANK_ACCOUNT_PATTERN = r"\b\d{9,18}\b"
URL_PATTERN = r"https?://[^\s]+|www\.[^\s]+"


def extract_intelligence(history: list):
    """
    Extracts actionable scam intelligence from conversation history.
    Returns structured data for evaluator.
    """

    upi_ids = set()
    bank_accounts = set()
    phishing_links = set()

    for msg in history:
        text = msg.get("content", "")

         
        for upi in re.findall(UPI_PATTERN, text):
            upi_ids.add(upi)

         
        for acc in re.findall(BANK_ACCOUNT_PATTERN, text):
            bank_accounts.add(acc)

        
        for url in re.findall(URL_PATTERN, text):
            phishing_links.add(url)

    return {
        "upi_ids": list(upi_ids),
        "bank_accounts": list(bank_accounts),
        "phishing_links": list(phishing_links)
    }
