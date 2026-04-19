import logging
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    MessageHandler,
    filters,
)
from bot.handlers import Handlers

logger = logging.getLogger(__name__)


class MetricsBot:
    def __init__(self, token: str):
        self.token = token
        self.application = None
        self.handlers = Handlers()

    async def start(self):
        """Start the bot"""
        self.application = Application.builder().token(self.token).build()

        # Register handlers
        self._register_handlers()

        # Start polling
        await self.application.initialize()
        await self.application.start()
        await self.application.updater.start_polling()

        logger.info("Bot started successfully")

    async def stop(self):
        """Stop the bot"""
        if self.application:
            await self.application.updater.stop()
            await self.application.stop()
            await self.application.shutdown()
            logger.info("Bot stopped")

    def _register_handlers(self):
        """Register all command and callback handlers"""
        # Commands
        self.application.add_handler(CommandHandler("start", self.handlers.start_command))
        self.application.add_handler(CommandHandler("menu", self.handlers.menu_command))
        self.application.add_handler(CommandHandler("metrics", self.handlers.metrics_command))

        # Callback query handler for inline keyboard
        self.application.add_handler(CallbackQueryHandler(self.handlers.button_callback))

        # Error handler
        self.application.add_error_handler(self.handlers.error_handler)