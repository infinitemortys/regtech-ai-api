from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Dict

app = FastAPI()

# In-memory dummy sanction list for MVP
DUMMY_SANCTION_LIST = {
    "john doe": {"reason": "Terrorism financing", "risk_score": 0.9},
    "jane smith": {"reason": "Money laundering", "risk_score": 0.8},
    "thai cartel": {"reason": "Drug trafficking", "risk_score": 0.95}
}

class Transaction(BaseModel):
    sender_name: str
    receiver_name: str
    amount: float
    currency: str
    sender_country: str
    receiver_country: str
    # Add other relevant transaction details as needed

@app.post("/screen-transaction")
async def screen_transaction(transaction: Transaction):
    sender_name_lower = transaction.sender_name.lower()
    receiver_name_lower = transaction.receiver_name.lower()

    sanction_hit = False
    risk_score = 0.0
    reason = "No sanction hit detected."

    if sender_name_lower in DUMMY_SANCTION_LIST:
        hit_info = DUMMY_SANCTION_LIST[sender_name_lower]
        sanction_hit = True
        risk_score = max(risk_score, hit_info["risk_score"])
        reason = f"Potential sender sanction hit: {hit_info['reason']}"
    
    if receiver_name_lower in DUMMY_SANCTION_LIST:
        hit_info = DUMMY_SANCTION_LIST[receiver_name_lower]
        sanction_hit = True
        risk_score = max(risk_score, hit_info["risk_score"])
        if reason == "No sanction hit detected.":
            reason = f"Potential receiver sanction hit: {hit_info['reason']}"
        else:
            reason += f" and potential receiver sanction hit: {hit_info['reason']}"

    # Minimal logic for Thailand focus (expand later)
    if transaction.receiver_country.lower() == "thailand" and sanction_hit:
        # Example: specific Thai regulation check (dummy)
        if risk_score > 0.8:
            reason += " (High risk for Thailand cross-border)."

    return {
        "transaction_id": "dummy-txn-123", # Replace with actual transaction ID from input if available
        "sanction_hit": sanction_hit,
        "risk_score": risk_score,
        "reason": reason,
        "details": {
            "sender_name_screened": transaction.sender_name,
            "receiver_name_screened": transaction.receiver_name,
            "target_jurisdiction_focus": "Thailand"
        }
    }

@app.get("/")
async def root():
    return {"message": "RegTech AI API is running"}
