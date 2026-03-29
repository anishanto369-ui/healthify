import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uvicorn
from backend.agents.privacy_shield import redact_pii
from backend.agents.clinical_auditor import app as auditor_graph

app = FastAPI()

# THE FIX: This tells your Mac to let the Website talk to the AI
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class AuditRequest(BaseModel):
    raw_record: str

@app.post("/api/audit")
async def run_audit(request: AuditRequest):
    sanitized_text = redact_pii(request.raw_record)
    # This runs the upgraded Auditor with History and Medicine Solutions
    result = auditor_graph.invoke({"raw_record": request.raw_record, "sanitized_record": sanitized_text})
    return {
        "sanitized_record": sanitized_text,
        "final_audit": result["final_audit"]
    }

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
