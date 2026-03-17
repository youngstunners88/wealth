import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))
from langgraph.graph import StateGraph, END
from workspaces.healthcare.orchestration.state import StateSchema
from workspaces.healthcare.orchestration.protocols.mcp_client import call_mcp_tool
from workspaces.healthcare.orchestration.protocols.a2a import send_a2a_message
from workspaces.skills.humanizer.scripts.humanize import humanize_json
import logging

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
workflow.add_edge("payer", "followup")
workflow.add_edge("followup", "monitor")
workflow.add_edge("monitor", END)

app = workflow.compile()

if __name__ == "__main__":
    # Example run
    result = app.invoke({"patient_id": "12345"})
    print(result)