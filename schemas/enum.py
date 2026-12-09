from enum import Enum


class Intent(str, Enum):
    EMAIL = "email"
    TASKS = "tasks"
    CALENDAR = "calendar"


class AgentName(str, Enum):
    INTENT_CLASSIFIER_AGENT = "intent_classifier_agent"
    EMAIL_AGENT = "email_agent"
    TASKS_AGENT = "tasks_agent"
    CALENDAR_AGENT = "calendar_agent"
    RESPONSE_AGENT = "response_agent"