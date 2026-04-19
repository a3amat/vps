import asyncio
import logging
import os
from dotenv import load_dotenv
from bot.bot import MetricsBot

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)
logger = logging.getLogger(__name__)


async def main():
    """Main function to run the bot"""
    token = os.getenv("BOT_TOKEN")

    if not token:
        logger.error("BOT_TOKEN not found in environment variables")
        return

    bot = MetricsBot(token)

    try:
        await bot.start()
        logger.info("Bot is running. Press Ctrl+C to stop.")
        # Keep the bot running
        await asyncio.Event().wait()
    except KeyboardInterrupt:
        logger.info("Received interrupt signal")
    finally:
        await bot.stop()


if __name__ == "__main__":
    asyncio.run(main())
    