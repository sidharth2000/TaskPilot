from typing import TypedDict,Literal,Any

from schemas.enum import Intent,AgentName


class Message(TypedDict, total=False):

    role: Literal["user", "assistant", "tool"]

    agent: AgentName | None

    content: str | None

    tool_name: str | None
    tool_call_id: str | None
    tool_args: dict[str, Any] | None

    tool_result: Any


class TaskPilotState(TypedDict):
    # current message
    current_message: str
    # conversation history - including individual agent,tool outputs
    conversation_history:list[Message]
    # classified intent
    current_intent: Intent
    # Final response to the user
    output_message: str