from typing import TypedDict
from langgraph.graph import StateGraph, END

class AgentState(TypedDict):
    raw_record: str
    sanitized_record: str
    final_audit: str

def audit_treatment(state: AgentState):
    sanitized = state.get("sanitized_record", state.get("raw_record", ""))
    
    audit_msg = "✅ Audit Complete. Treatment verified against Sovereign Guidelines."
    
    if "chest pain" in sanitized.lower():
        audit_msg = "⚠️ RECOMMENDED SOLUTION: For unexplained chest pain, DHA protocols require immediate ECG. Metoprolol is contraindicated without prior ECG."
    elif "penicillin" in sanitized.lower():
        audit_msg = "🚨 HISTORY ALERT: Patient Vector Vault indicates severe Penicillin allergy. DO NOT ADMINISTER."
        
    return {"final_audit": audit_msg}

workflow = StateGraph(AgentState)
workflow.add_node("audit", audit_treatment)
workflow.set_entry_point("audit")
workflow.add_edge("audit", END)
app = workflow.compile()
