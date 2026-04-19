import aiohttp
from metrics.base import BaseMetric


class CryptoMetrics(BaseMetric):
    """Cryptocurrency price metrics"""

    @property
    def name(self) -> str:
        return "Crypto Prices"

    async def get_metrics(self):
        """Get cryptocurrency prices"""
        async with aiohttp.ClientSession() as session:
            # Get top cryptocurrencies
            url = "https://api.coingecko.com/api/v3/simple/price"
            params = {
                "ids": "bitcoin,ethereum,cardano,dogecoin",
                "vs_currencies": "usd",
                "include_24hr_change": "true",
            }

            async with session.get(url, params=params) as response:
                if response.status == 200:
                    return await response.json()
                else:
                    raise Exception(f"API error: {response.status}")

    def format_for_telegram(self, data) -> str:
        """Format crypto prices for Telegram"""
        if not data:
            return "❌ *Crypto Prices*: Unable to fetch data"

        lines = ["💰 *Cryptocurrency Prices*", "━━━━━━━━━━━━━━━━━"]

        crypto_names = {
            "bitcoin": ("₿ Bitcoin", "BTC"),
            "ethereum": ("Ξ Ethereum", "ETH"),
            "cardano": ("₳ Cardano", "ADA"),
            "dogecoin": ("Ð Dogecoin", "DOGE"),
        }

        for crypto_id, (name, symbol) in crypto_names.items():
            if crypto_id in data:
                price = data[crypto_id]["usd"]
                change = data[crypto_id].get("usd_24h_change", 0)
                change_emoji = "📈" if change > 0 else "📉" if change < 0 else "➡️"

                lines.append(f"\n{name} ({symbol})")
                lines.append(f"  💵 ${price:,.2f}")
                lines.append(f"  {change_emoji} 24h: {change:+.2f}%")

        return "\n".join(lines)
        