import discord
from discord.ext import commands, tasks
import psutil
import datetime
from app.core.config import settings

class ServerMonitor(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot
        self.system_status_check.start()

    def cog_unload(self):
        self.system_status_check.cancel()

    @tasks.loop(hours=1)
    async def system_status_check(self):
        await self.bot.wait_until_ready()

        channel_id = settings.CH_SERVER_MONITOR
        if not channel_id:
            return

        channel = self.bot.get_channel(channel_id)
        if not channel:
            return

        cpu_usage = psutil.cpu_percent(interval=1)
        ram = psutil.virtual_memory()

        if cpu_usage > 80 or ram.percent > 80:
            color = 0xe74c3c # Merah
            status = "⚠️ HIGH LOAD DETECTED"
        else:
            color = 0x2ecc71 # Hijau
            status = "✅ SYSTEM HEALTHY"

        # 3. Buat Laporan (Embed)
        embed = discord.Embed(
            title="☁️ Server Health Check",
            description=f"**Status:** {status}",
            color=color,
            timestamp=datetime.datetime.now()
        )

        # Baris CPU
        embed.add_field(
            name="CPU Usage",
            value=f"`{cpu_usage}%`",
            inline=True
        )

        # Baris RAM
        # Convert Byte ke GB
        used_gb = round(ram.used / (1024 ** 3), 2)
        total_gb = round(ram.total / (1024 ** 3), 2)
        embed.add_field(
            name="RAM Usage",
            value=f"`{ram.percent}%` ({used_gb}GB / {total_gb}GB)",
            inline=True
        )

        # Baris Disk (Opsional)
        disk = psutil.disk_usage('/')
        free_disk = round(disk.free / (1024 ** 3), 2)
        embed.add_field(name="Free Disk", value=f"`{free_disk} GB`", inline=False)

        await channel.send(embed=embed)

    @system_status_check.before_loop
    async def before_monitoring(self):
        await self.bot.wait_until_ready()

    # --- Manual Check Command ---
    @commands.command(name="check_health")
    async def manual_check(self, ctx):
        await ctx.send("🔍 Checking system vitals...")
        # Trigger loop function secara manual
        await self.system_status_check()

async def setup(bot: commands.Bot):
    await bot.add_cog(ServerMonitor(bot))
