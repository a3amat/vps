from telegram import InlineKeyboardButton, InlineKeyboardMarkup


class Keyboards:
    @staticmethod
    def main_menu():
        """Main menu keyboard"""
        keyboard = [
            [InlineKeyboardButton("📊 System Metrics", callback_data="metric_system")],
            [InlineKeyboardButton("💰 Crypto Prices", callback_data="metric_crypto")],
            [InlineKeyboardButton("🌤 Weather", callback_data="metric_weather")],
            [InlineKeyboardButton("📈 All Metrics", callback_data="metric_all")],
            [InlineKeyboardButton("❓ Help", callback_data="help")],
        ]
        return InlineKeyboardMarkup(keyboard)

    @staticmethod
    def metric_actions():
        """Actions after showing metric"""
        keyboard = [
            [InlineKeyboardButton("🔄 Refresh", callback_data="refresh_metric")],
            [InlineKeyboardButton("◀️ Main Menu", callback_data="main_menu")],
        ]
        return InlineKeyboardMarkup(keyboard)

    @staticmethod
    def back_to_menu():
        """Simple back button"""
        keyboard = [[InlineKeyboardButton("◀️ Back to Menu", callback_data="main_menu")]]
        return InlineKeyboardMarkup(keyboard)
        