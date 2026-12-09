from langgraph.graph import END

from graph.state import TaskPilotState


def route_after_intent(state:TaskPilotState) -> str:
    intent = state.get("current_intent")

    if hasattr(intent, "value"):
        intent = intent.value

    routes = {
        "email": "email_agent",
        "tasks": "tasks_agent",
        "calendar": "calendar_agent",
        "general": END,
    }

    return routes.get(intent, END)
