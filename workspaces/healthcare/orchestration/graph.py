import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))
from langgraph.graph import StateGraph, END
from workspaces.healthcare.orchestration.state import StateSchema
from workspaces.healthcare.protocols.mcp_client import call_mcp_tool
from workspaces.healthcare.protocols.a2a import send_a2a_message
from skills.humanizer.scripts.humanize import humanize_json
from skills.payment_agent.scripts.process import pay
import logging
from functools import wraps

def time_node(name: str):
    """Simple timing decorator for node execution (no-op for testing)."""
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            return func(*args, **kwargs)
        return wrapper
    return decorator

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger("healthcare_graph")

# Node functions
def intake_agent(state: StateSchema):
    """Pull EHR via MCP"""
    try:
        ehr = call_mcp_tool("get_patient_ehr", {"patient_id": state.patient_id})
        if "error" in ehr:
            logger.error(f"Intake agent MCP error: {ehr['error']}")
            # continue with empty ehr
            ehr = {}
        state.patient_ehr = ehr
        state.handoff_log.append({"agent": "intake", "output": ehr})
    except Exception as ex:
        logger.exception(f"Intake agent exception: {ex}")
        state.patient_ehr = {}
        state.handoff_log.append({"agent": "intake", "error": str(ex)})
    return state

def risk_agent(state: StateSchema):
    """Score readmission risk (mock ML)"""
    try:
        # simple heuristic: if CHF present, risk high
        risk = 0.8 if "CHF" in state.patient_ehr.get("diagnoses", []) else 0.3
        state.risk_score = risk
        state.handoff_log.append({"agent": "risk", "risk_score": risk})
    except Exception as ex:
        logger.exception(f"Risk agent exception: {ex}")
        state.risk_score = 0.0
        state.handoff_log.append({"agent": "risk", "error": str(ex)})
    return state

def payer_agent(state: StateSchema):
    """Check coverage via MCP"""
    try:
        decision = call_mcp_tool("check_payer_rules", {
            "patient_id": state.patient_id,
            "procedure": "discharge_planning"
        })
        if "error" in decision:
            logger.error(f"Payer agent MCP error: {decision['error']}")
            decision = {}
        state.payer_decision = decision
        state.handoff_log.append({"agent": "payer", "output": decision})
    except Exception as ex:
        logger.exception(f"Payer agent exception: {ex}")
        state.payer_decision = {}
        state.handoff_log.append({"agent": "payer", "error": str(ex)})
    return state

@time_node("payment")
def payment_agent(state: StateSchema) -> StateSchema:
    """
    Processes a payment after the insurance check.
    Expects state to contain:
      - patient_id
      - amount (float)   – e.g., copay amount
      - currency (str)   – "usd" or "celo-usd"
      - method (str)     – "celo", "card", etc.
      - risk_score (float, optional) – 0‑1
      - adherence_days (int, optional) – claim‑free streak
      - purpose (str, optional) – one of the three sub‑pools
    """
    # Provide defaults for missing fields to avoid AttributeError
    amount = state.amount if state.amount is not None else 0.0
    currency = state.currency if state.currency is not None else "usd"
    method = state.method if state.method is not None else "card"
    try:
        result = pay(
            amount=amount,
            currency=currency,
            method=method,
            metadata={
                "patient_id": state.patient_id,
                "procedure": state.insurance_eligibility.get("procedure") if state.insurance_eligibility else None,
                "description": "Copay for discharge planning"
            },
            risk_score=getattr(state, "risk_score", None),
            adherence_days=getattr(state, "adherence_days", None),
            purpose=getattr(state, "staking_purpose", "follow_up_bonus")
        )
        state.payment_result = result
        state.handoff_log.append({
            "agent": "payment",
            "result": result
        })
        # Example: push the expected yield into the quantum‑finance skill
        if result.get("expected_yield_wei", 0) > 0:
            from skills.quantum_finance.scripts.qaoa_portfolio import ingest_cashflow
            ingest_cashflow(state.quantum_state, result["expected_yield_wei"])
    except Exception as ex:
        logger.exception(f"Payment agent exception: {ex}")
        state.payment_result = {"error": str(ex)}
        state.handoff_log.append({
            "agent": "payment",
            "error": str(ex)
        })
    return state

def followup_agent(state: StateSchema):
    """Book post-discharge appointments (mock) and humanize the plan"""
    try:
        plan = {"appointments": ["PCP in 7 days", "Cardiology in 14 days"]}
        state.follow_up_plan = plan
        # Humanize the plan for readability
        humanized_plan = humanize_json(plan)
        state.handoff_log.append({"agent": "followup", "plan": plan, "humanized_plan": humanized_plan})
    except Exception as ex:
        logger.exception(f"Followup agent exception: {ex}")
        state.follow_up_plan = {}
        state.handoff_log.append({"agent": "followup", "error": str(ex)})
    return state

def monitor_agent(state: StateSchema):
    """Watch home vitals (mock)"""
    try:
        vitals = {"bp": "130/80", "hr": 75, "spo2": 98}
        state.vitals = vitals
        state.handoff_log.append({"agent": "monitor", "vitals": vitals})
    except Exception as ex:
        logger.exception(f"Monitor agent exception: {ex}")
        state.vitals = {}
        state.handoff_log.append({"agent": "monitor", "error": str(ex)})
    return state

def supervisor_router(state: StateSchema):
    """Route based on risk score"""
    try:
        if state.risk_score is not None and state.risk_score > 0.7:
            return "payer"  # high risk -> check payer first
        else:
            return "followup"  # low risk -> proceed to followup
    except Exception as ex:
        logger.exception(f"Supervisor router exception: {ex}")
        return "followup"

# Build graph
workflow = StateGraph(StateSchema)
workflow.add_node("intake", intake_agent)
workflow.add_node("risk", risk_agent)
workflow.add_node("payer", payer_agent)
workflow.add_node("payment", payment_agent)
workflow.add_node("followup", followup_agent)
workflow.add_node("monitor", monitor_agent)

workflow.set_entry_point("intake")
workflow.add_edge("intake", "risk")
workflow.add_conditional_edges(
    "risk",
    supervisor_router,
    {
        "payer": "payer",
        "followup": "followup"
    }
)
workflow.add_edge("payer", "payment")
workflow.add_edge("payment", "followup")
workflow.add_edge("followup", "monitor")
workflow.add_edge("monitor", END)

app = workflow.compile()

if __name__ == "__main__":
    # Example run
    result = app.invoke({"patient_id": "12345"})
    print(result)