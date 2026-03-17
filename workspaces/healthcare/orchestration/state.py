from pydantic import BaseModel
from typing import List, Dict, Any, Optional
from datetime import datetime, timezone

class StateSchema(BaseModel):
    patient_id: str
    risk_score: Optional[float] = None
    handoff_log: List[Dict[str, Any]] = []
    patient_ehr: Optional[Dict[str, Any]] = None
    payer_decision: Optional[Dict[str, Any]] = None
    follow_up_plan: Optional[Dict[str, Any]] = None
    vitals: Optional[Dict[str, Any]] = None
    timestamp: datetime = datetime.now(timezone.utc)