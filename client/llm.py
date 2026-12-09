import os
import dspy

lm = dspy.LM(
    model="openai/gpt-6-luna",
    api_key=os.getenv("OPENAI_API_KEY"),
)

dspy.configure(lm=lm)