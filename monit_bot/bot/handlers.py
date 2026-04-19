import logging
from telegram import Update
from telegram.ext import ContextTypes
from bot.keyboards import Keyboards
from metrics import SystemMetrics, CryptoMetrics, WeatherMetrics

logger = logging.getLogger(__name__)


class Handlers:
    def __init__(self):
        self.metrics_registry = {
            "system": SystemMetrics(),
            "crypto": CryptoMetrics(),
            "weather": WeatherMetrics(),
        }

    async def start_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle /start command"""
        await update.message.reply_text(
            "👋 Welcome to Metrics Bot!\n\n"
            "I can send you various metrics and statistics.\n"
            "Use /menu to see available options or click the button below.",
            reply_markup=Keyboards.main_menu(),
        )

    async def menu_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle /menu command"""
        await update.message.reply_text(
            "📋 Main Menu - Choose a metric:", reply_markup=Keyboards.main_menu()
        )

    async def metrics_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle /metrics command"""
        await update.message.reply_text(
            "📊 Available metrics:", reply_markup=Keyboards.main_menu()
        )

    async def button_callback(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle button callbacks"""
        query = update.callback_query
        await query.answer()

        callback_data = query.data

        if callback_data.startswith("metric_"):
            metric_name = callback_data.replace("metric_", "")
            await self._send_metric(query, metric_name)

        elif callback_data == "metric_all":
            await self._send_all_metrics(query)

        elif callback_data == "refresh_metric":
            # Refresh the last sent metric
            last_metric = context.user_data.get("last_metric")
            if last_metric:
                await self._send_metric(query, last_metric)

        elif callback_data == "main_menu":
            await query.edit_message_text(
                "📋 Main Menu - Choose a metric:", reply_markup=Keyboards.main_menu()
            )

        elif callback_data == "help":
            await query.edit_message_text(
                "ℹ️ *Bot Help*\n\n"
                "Commands:\n"
                "/start - Start the bot\n"
                "/menu - Show main menu\n"
                "/metrics - Show available metrics\n\n"
                "You can request metrics by clicking buttons in the menu.\n"
                "Each metric will be sent to this chat.",
                parse_mode="Markdown",
                reply_markup=Keyboards.back_to_menu(),
            )

    async def _send_metric(self, query, metric_name: str):
        """Send specific metric"""
        metric = self.metrics_registry.get(metric_name)

        if not metric:
            await query.edit_message_text(
                f"❌ Metric '{metric_name}' not found!", reply_markup=Keyboards.back_to_menu()
            )
            return

        # Store last metric for refresh
        query.message.chat.id
        if hasattr(query, "message"):
            context = query.message.chat.id
            # Store in context user data (you'd need to pass context properly)
            # For simplicity, we're just sending without refresh in this example

        # Get metric data
        try:
            metric_data = await metric.get_metrics()
            formatted_data = metric.format_for_telegram(metric_data)

            await query.edit_message_text(
                formatted_data, parse_mode="Markdown", reply_markup=Keyboards.metric_actions()
            )
        except Exception as e:
            logger.error(f"Error getting metric {metric_name}: {e}")
            await query.edit_message_text(
                f"❌ Error getting {metric_name} metrics. Please try again later.",
                reply_markup=Keyboards.back_to_menu(),
            )

    async def _send_all_metrics(self, query):
        """Send all available metrics"""
        all_metrics = []

        for name, metric in self.metrics_registry.items():
            try:
                data = await metric.get_metrics()
                formatted = metric.format_for_telegram(data)
                all_metrics.append(formatted)
            except Exception as e:
                logger.error(f"Error getting {name} metrics: {e}")
                all_metrics.append(f"❌ *{name.upper()}*: Error fetching data\n")

        combined = "\n\n" + "=" * 30 + "\n\n".join(all_metrics)

        # Split if too long
        if len(combined) > 4000:
            await query.edit_message_text(
                "📊 *All Metrics*\n\n" + all_metrics[0], parse_mode="Markdown"
            )
            for metric in all_metrics[1:]:
                await query.message.reply_text(metric, parse_mode="Markdown")
        else:
            await query.edit_message_text(
                "📊 *All Metrics*\n\n" + combined, parse_mode="Markdown"
            )

    async def error_handler(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle errors"""
        logger.error(f"Update {update} caused error {context.error}")
        if update and update.effective_message:
            await update.effective_message.reply_text(
                "⚠️ An error occurred. Please try again later."
            )
            