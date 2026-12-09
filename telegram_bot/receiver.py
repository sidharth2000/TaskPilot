
import asyncio

from telegram import Update
from telegram.ext import (
    Application,
    MessageHandler,
    ContextTypes,
    filters,
)


async def handle_message(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
):
    user_message = update.message.text

    # Send loading message
    loading_message = await update.message.reply_text(
        "TaskPilot is processing..."
    )

    # Simulate processing
    await asyncio.sleep(2)

    # Replace loading message
    await loading_message.edit_text(
        f"TaskPilot is connected successfully!\n\n"
        f"You said: {user_message}"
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
