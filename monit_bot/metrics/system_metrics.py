import psutil
import platform
from datetime import datetime
from metrics.base import BaseMetric


class SystemMetrics(BaseMetric):
    """System performance metrics"""

    @property
    def name(self) -> str:
        return "System Metrics"

    async def get_metrics(self):
        """Get system metrics"""
        return {
            "cpu_percent": psutil.cpu_percent(interval=1),
            "cpu_count": psutil.cpu_count(),
            "memory": psutil.virtual_memory(),
            "disk": psutil.disk_usage("/"),
            "os": platform.system(),
            "os_version": platform.version(),
            "uptime": datetime.now() - datetime.fromtimestamp(psutil.boot_time()),
        }

    def format_for_telegram(self, data) -> str:
        """Format system metrics for Telegram"""
        memory = data["memory"]
        disk = data["disk"]

        return (
            f"🖥 *System Metrics*\n"
            f"━━━━━━━━━━━━━━━━━\n"
            f"💻 OS: {data['os']} {data['os_version']}\n"
            f"⏱ Uptime: {str(data['uptime']).split('.')[0]}\n"
            f"━━━━━━━━━━━━━━━━━\n"
            f"📊 *CPU*\n"
            f"  • Usage: {data['cpu_percent']}%\n"
            f"  • Cores: {data['cpu_count']}\n"
            f"━━━━━━━━━━━━━━━━━\n"
            f"💾 *Memory*\n"
            f"  • Total: {memory.total / (1024**3):.1f} GB\n"
            f"  • Used: {memory.used / (1024**3):.1f} GB\n"
            f"  • Available: {memory.available / (1024**3):.1f} GB\n"
            f"  • Usage: {memory.percent}%\n"
            f"━━━━━━━━━━━━━━━━━\n"
            f"💿 *Disk*\n"
            f"  • Total: {disk.total / (1024**3):.1f} GB\n"
            f"  • Used: {disk.used / (1024**3):.1f} GB\n"
            f"  • Free: {disk.free / (1024**3):.1f} GB\n"
            f"  • Usage: {disk.percent}%"
        )
        