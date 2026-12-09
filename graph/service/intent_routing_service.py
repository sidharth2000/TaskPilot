from typing import Literal

import dspy
from client import llm 


class IntentRouter(dspy.Signature):
    """
    You are TaskPilot's Router Agent, responsible for routing user messages
    to Gmail, Google Tasks, or Google Calendar agents.

    Analyse current_message, conversation_history, and current_intent.

    Rules:
    - If the message continues an existing intent through additional
      information, clarification, or follow-up, retain current_intent.
    - If the user introduces a new request, identify its intent.
    - If the message is a greeting, casual conversation, thanks, or a
      general question about TaskPilot, return "general" with an appropriate
      conversational response.
    - If the intent is unclear, return "general" and ask for clarification.

    Supported intents: email, tasks, calendar, general.

    Generate a response only for "general".
    """

    conversation_history: str = dspy.InputField()
    current_intent: str = dspy.InputField()
    current_message: str = dspy.InputField()

    intent: Literal["email", "tasks", "calendar", "general"] = dspy.OutputField()
    response: str = dspy.OutputField(desc="Conversational reply when intent is general. Empty otherwise.")


router = dspy.Predict(IntentRouter)