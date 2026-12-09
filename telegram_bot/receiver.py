import asyncio

from telegram import Update
from telegram.ext import (
    Application,
    MessageHandler,
    ContextTypes,
    filters,
)

from graph.builder import build_graph


# Build graph once during initialization
taskpilot_graph = build_graph()


async def handle_message(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
):
    user_message = update.message.text

    loading_message = await update.message.reply_text(
        "TaskPilot is processing..."
    )

    try:
        initial_state = {
            "current_message": user_message,
            "conversation_history": [],
            "current_intent": None,
        }

        result = await taskpilot_graph.ainvoke(initial_state)
        
        print(result)

        final_message = result.get(
            "output_message",
            "Something went wrong.",
        )

        await loading_message.edit_text("done")

    except Exception as e:
        print(f"TaskPilot error: {e}")

        await loading_message.edit_text(
            "Sorry, something went wrong while processing your request."
        )


async def start_receiver(token: str):

    application = (
        Application.builder()
        .token(token)
        .build()
    )

    application.add_handler(
        MessageHandler(
            filters.TEXT & ~filters.COMMAND,
            handle_message,
        )
    )

    print("TaskPilot Telegram receiver started.")

    await application.initialize()
    await application.start()
    await application.updater.start_polling()

    return application