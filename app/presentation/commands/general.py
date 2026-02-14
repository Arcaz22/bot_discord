import discord
from discord.ext import commands
from app.core.config import settings
import platform

class General(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_ready(self):
        print(f"✅ General Module Loaded")

    # --- COMMANDS ---

    @commands.command(name="ping")
    async def ping(self, ctx):
        latency = round(self.bot.latency * 1000)
        await ctx.send(f"🏓 Pong! Latency: `{latency}ms`")

    @commands.command(name="status")
    async def system_status(self, ctx):
        """
        Menampilkan info server bot berjalan (ZONA 3 info).
        """
        embed = discord.Embed(title="System Status", color=0x3498db)
        embed.add_field(name="Python Version", value=platform.python_version(), inline=True)
        embed.add_field(name="Discord.py", value=discord.__version__, inline=True)
        embed.add_field(name="OS", value=f"{platform.system()} {platform.release()}", inline=False)
        await ctx.send(embed=embed)

    # --- EVENTS (Welcome Message) ---

    @commands.Cog.listener()
    async def on_member_join(self, member: discord.Member):
        """
        Mengirim pesan sambutan otomatis ke channel Welcome (ZONA 1).
        """
        channel_id = settings.CH_WELCOME
        channel = self.bot.get_channel(channel_id)

        if channel:
            embed = discord.Embed(
                title=f"Welcome to Dev Studio, {member.name}!",
                description=(
                    "Selamat datang di server development kami.\n\n"
                    "📜 **Rules:** Check `#welcome-rules`\n"
                    "🤝 **Client:** Silakan ke `#client-lounge`\n"
                    "🚀 **Portfolio:** Lihat `#portfolio-showcase`"
                ),
                color=0xf1c40f # Gold/Yellow welcome color
            )
            embed.set_thumbnail(url=member.display_avatar.url)
            embed.set_footer(text=f"User ID: {member.id}")

            await channel.send(f"Hi {member.mention}!", embed=embed)

async def setup(bot: commands.Bot):
    await bot.add_cog(General(bot))
