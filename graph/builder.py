from langgraph.graph import StateGraph, START, END

from graph.state import TaskPilotState
from graph.nodes import intent_classifier_agent,email_domain_agent,tasks_domain_agent,calendar_domain_agent
from graph.routing import route_after_intent


def build_graph():

    builder = StateGraph(TaskPilotState)
    builder.add_node("intent_router", intent_classifier_agent)
    builder.add_node("email_agent", email_domain_agent)
    builder.add_node("tasks_agent", tasks_domain_agent)
    builder.add_node("calendar_agent", calendar_domain_agent)

    builder.add_edge(START, "intent_router")

    builder.add_conditional_edges(
        "intent_router",
        route_after_intent,
    )

    builder.add_edge("email_agent", END)
    builder.add_edge("tasks_agent", END)
    builder.add_edge("calendar_agent", END)

    return builder.compile()