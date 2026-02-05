from pydantic import BaseModel, Field
from typing import List, Optional, Dict


# ---------- Request Schema ----------
class HoneypotRequest(BaseModel):
    conversation_id: str = Field(..., example="conv_12345")
    message: str = Field(..., example="Your bank account is blocked. Click this link")
    timestamp: Optional[str] = Field(None, example="2026-02-03T12:00:00Z")


# ---------- Extracted Intelligence ----------
class ExtractedIntelligence(BaseModel):
    bank_accounts: List[str] = []
    upi_ids: List[str] = []
    phishing_links: List[str] = []


# ---------- Engagement Metrics ----------
class EngagementMetrics(BaseModel):
    scam_detected: bool
    turns: int
    engagement_duration_seconds: float


# ---------- Response Schema ----------
class HoneypotResponse(BaseModel):
    conversation_id: str
    scam_detected: bool
    scam_type: str
    confidence_score: float
    agent_activated: bool
    agent_reply: Optional[str]
    extracted_intelligence: Dict
    timestamp: str
