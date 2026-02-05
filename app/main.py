from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime

from app.auth import verify_api_key
from app.detector import detect_scam
from app.agent import agent_reply
from app.memory import ConversationMemory
from app.extractor import extract_intelligence
from app.schemas import HoneypotRequest, HoneypotResponse
from app.mock_scammer import generate_mock_message   # 🆕 IMPORT

app = FastAPI(
    title="Agentic Honeypot API",
    description="AI-powered scam detection and engagement system",
    version="1.0.0"
)

 
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

memory = ConversationMemory()
 
@app.post("/honeypot", response_model=HoneypotResponse)
def honeypot_endpoint(
    payload: HoneypotRequest,
    api_key: bool = Depends(verify_api_key)
):
    return process_message(payload.conversation_id, payload.message)


 
@app.get("/mock-scam")
def run_mock_scammer():
    """
    Auto generate fake scammer message and send to honeypot
    """
    fake = generate_mock_message()
    result = process_message(fake["conversation_id"], fake["message"])
    return result

 
def process_message(conversation_id: str, message: str):

    memory.add_message(conversation_id, "scammer", message)

    scam_detected, scam_type, confidence = detect_scam(message)

    agent_response = None
    extracted_data = {
        "upi_ids": [],
        "bank_accounts": [],
        "phishing_links": []
    }

    if scam_detected:
        agent_response = agent_reply(
            conversation_id,
            memory.get_history(conversation_id)
        )

        memory.add_message(conversation_id, "agent", agent_response)

        extracted_data = extract_intelligence(
            memory.get_history(conversation_id)
        )

    return HoneypotResponse(
        conversation_id=conversation_id,
        scam_detected=scam_detected,
        scam_type=scam_type,
        confidence_score=confidence,
        agent_activated=scam_detected,
        agent_reply=agent_response,
        extracted_intelligence=extracted_data,
        timestamp=datetime.utcnow().isoformat()
    )
