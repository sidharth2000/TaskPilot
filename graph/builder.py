from langgraph.graph import StateGraph, START, END

from graph.state import TaskPilotState
from graph.nodes import intent_classifier


def build_graph():

    builder = StateGraph(TaskPilotState)

    builder.add_node("intent_classifier", intent_classifier)

    builder.add_edge(START, "intent_classifier")
    builder.add_edge("intent_classifier", END)

    return builder.compile()