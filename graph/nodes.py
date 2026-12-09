from graph.state import TaskPilotState
from graph.service.intent_routing_service import router


# --------------------------------------------------------------------------
# Intent Classifier
# --------------------------------------------------------------------------

async def intent_classifier_agent(state: TaskPilotState):
    result = router(
        conversation_history=state["conversation_history"],
        current_intent=state["current_intent"],
        current_message=state["current_message"],
    )

    return {
        "current_intent" : result.intent,
        "output_message" : result.response
    }


# --------------------------------------------------------------------------
# Email Node
# --------------------------------------------------------------------------

async def email_domain_agent(state: TaskPilotState):
    pass


# --------------------------------------------------------------------------
# Tasks Node
# --------------------------------------------------------------------------

async def tasks_domain_agent(state: TaskPilotState):
    pass


# --------------------------------------------------------------------------
# Calendar Node
# --------------------------------------------------------------------------

async def calendar_domain_agent(state: TaskPilotState):
    pass