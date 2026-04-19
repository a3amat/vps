import os
import aiohttp
from metrics.base import BaseMetric


class WeatherMetrics(BaseMetric):
    """Weather metrics"""

    @property
    def name(self) -> str:
        return "Weather"

    async def get_metrics(self):
        """Get weather data"""
        api_key = os.getenv("OPENWEATHER_API_KEY")
        if not api_key:
            raise Exception("Weather API key not configured")

        # You can make this configurable
        city = "London"
        url = f"http://api.openweathermap.org/data/2.5/weather"
        params = {"q": city, "appid": api_key, "units": "metric"}

        async with aiohttp.ClientSession() as session:
            async with session.get(url, params=params) as response:
                if response.status == 200:
                    return await response.json()
                else:
                    raise Exception(f"Weather API error: {response.status}")

    def format_for_telegram(self, data) -> str:
        """Format weather for Telegram"""
        if not data:
            return "❌ *Weather*: Unable to fetch data"

        weather = data["weather"][0]
        main = data["main"]
        wind = data["wind"]

        weather_emoji = {
            "Clear": "☀️",
            "Clouds": "☁️",
            "Rain": "🌧",
            "Snow": "❄️",
            "Thunderstorm": "⛈",
            "Drizzle": "🌦",
            "Mist": "🌫",
        }.get(weather["main"], "🌡")

        return (
            f"🌤 *Weather Information*\n"
            f"━━━━━━━━━━━━━━━━━\n"
            f"📍 {data.get('name', 'Unknown')}, {data.get('sys', {}).get('country', '')}\n"
            f"{weather_emoji} {weather['description'].capitalize()}\n"
            f"━━━━━━━━━━━━━━━━━\n"
            f"🌡 *Temperature*\n"
            f"  • Current: {main['temp']:.1f}°C\n"
            f"  • Feels like: {main['feels_like']:.1f}°C\n"
            f"  • Min: {main['temp_min']:.1f}°C | Max: {main['temp_max']:.1f}°C\n"
            f"━━━━━━━━━━━━━━━━━\n"
            f"💨 *Other*\n"
            f"  • Humidity: {main['humidity']}%\n"
            f"  • Pressure: {main['pressure']} hPa\n"
            f"  • Wind: {wind['speed']:.1f} m/s"
        )
        