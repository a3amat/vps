from abc import ABC, abstractmethod


class BaseMetric(ABC):
    """Base class for all metrics"""

    @abstractmethod
    async def get_metrics(self):
        """Fetch metrics data"""
        pass

    @abstractmethod
    def format_for_telegram(self, data) -> str:
        """Format metrics for Telegram message"""
        pass

    @property
    @abstractmethod
    def name(self) -> str:
        """Metric name"""
        pass
    