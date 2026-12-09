from graph.state import TaskPilotState
from graph.service.intent_routing_service import router


# --------------------------------------------------------------------------
# Intent Classifier
# --------------------------------------------------------------------------

async def intent_classifier(state: TaskPilotState):
    result = router(
        conversation_history=state["conversation_history"],
        current_intent=state["current_intent"],
        current_message=state["current_message"],
    )
    intent = result.intent
    if intent == "general":
        print("hello")
        print(result)
    return {
        "current_intent" : intent
    }


# --------------------------------------------------------------------------
# Email Node
# --------------------------------------------------------------------------

async def email_node(state: TaskPilotState):
    pass


# --------------------------------------------------------------------------
# Tasks Node
# --------------------------------------------------------------------------

async def tasks_node(state: TaskPilotState):
    pass


# --------------------------------------------------------------------------
# Calendar Node
# --------------------------------------------------------------------------

async def calendar_node(state: TaskPilotState):
    pass