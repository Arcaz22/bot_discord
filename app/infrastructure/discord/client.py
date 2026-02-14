import discord
from discord.ext import commands
from app.core.config import settings

class DevBot(commands.Bot):
    def __init__(self):
        intents = discord.Intents.default()
        intents.members = True
        intents.message_content = True

        super().__init__(
            command_prefix="!",
            intents=intents,
            help_command=None
        )

    async def setup_hook(self):
        extensions = [
            "app.presentation.commands.general",
            "app.presentation.commands.admin",
            "app.presentation.commands.monitor"
        ]

        for ext in extensions:
            try:
                await self.load_extension(ext)
                print(f"✅ Loaded extension: {ext}")
            except Exception as e:
                print(f"❌ Failed to load {ext}: {e}")

        print(f"Logged in as {self.user} (ID: {self.user.id})")

    async def on_ready(self):
        print("------")
        print(f"✅ System Online: {self.user} is active")
        print(f"🆔 Bot ID: {self.user.id}")

        await self.change_presence(
            activity=discord.Activity(
                type=discord.ActivityType.watching,
                name="⚡ Automation Center"
            ),
            status=discord.Status.online
        )

bot = DevBot()
