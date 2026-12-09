
import os
from dotenv import load_dotenv
load_dotenv()

from telegram_bot.receiver import start_receiver





async def main():

    telegram_token = os.getenv("TELEGRAM_BOT_TOKEN")

    if not telegram_token:
        raise ValueError("TELEGRAM_BOT_TOKEN is missing")

    # Initialize application components here

    # Start Telegram receiver
    telegram_app = await start_receiver(telegram_token)

    print("TaskPilot is running.")

    try:
        # Keep application alive
        import asyncio
        await asyncio.Event().wait()

    finally:
        await telegram_app.updater.stop()
        await telegram_app.stop()
        await telegram_app.shutdown()


if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
