import discord
from discord.ext import commands

class Admin(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    # ==========================================
    # BAGIAN 1: HELPER (Alat Bantu)
    # ==========================================
    async def get_or_create_role(self, guild, name, color, hoist=True):
        """Mencari role, jika tidak ada baru buat."""
        role = discord.utils.get(guild.roles, name=name)
        if not role:
            role = await guild.create_role(name=name, color=color, hoist=hoist)
            print(f"✅ Created Role: {name}")
        return role

    async def get_or_create_category(self, guild, name, overwrites=None):
        """Mencari kategori, jika tidak ada baru buat."""
        category = discord.utils.get(guild.categories, name=name)
        if not category:
            category = await guild.create_category(name, overwrites=overwrites)
            print(f"✅ Created Category: {name}")
        return category

    async def get_or_create_channel(self, guild, category, name, overwrites=None):
        """Mencari channel, jika tidak ada baru buat."""
        channel = discord.utils.get(guild.text_channels, name=name, category_id=category.id)
        if not channel:
            channel = await guild.create_text_channel(name, category=category, overwrites=overwrites)
            print(f"✅ Created Channel: {name}")
        else:
            # Update permission jika channel sudah ada agar aman
            if overwrites:
                await channel.edit(overwrites=overwrites)
        return channel

    # ==========================================
    # BAGIAN 2: EVENT (Otomatis Jalan)
    # ==========================================
    @commands.Cog.listener()
    async def on_member_join(self, member):
        """
        Otomatis memberikan role 'Valued Client' saat user baru join.
        """
        # Jangan kasih role ke Bot lain
        if member.bot:
            return

        guild = member.guild
        role_client = discord.utils.get(guild.roles, name="Valued Client")

        if role_client:
            try:
                await member.add_roles(role_client)
                print(f"🤝 Auto-Role: {member.name} otomatis menjadi Client.")
            except Exception as e:
                print(f"❌ Gagal memberikan role: {e}")

    # ==========================================
    # BAGIAN 3: COMMAND SETUP (Admin Only)
    # ==========================================
    @commands.command(name="setup_server")
    @commands.has_permissions(administrator=True)
    async def setup_server(self, ctx):
        guild = ctx.guild
        await ctx.send("🏗️ **Sedang Membangun Kantor Digital...**")

        # 1. BUAT JABATAN (ROLES)
        # Role: Core Team (Warna Biru Teal) - Bisa lihat semua
        role_team = await self.get_or_create_role(guild, "Core Team", discord.Color.teal())

        # Role: Client (Warna Emas) - Cuma lihat Zona 1
        role_client = await self.get_or_create_role(guild, "Valued Client", discord.Color.gold())

        # 2. RACIK KUNCI PINTU (PERMISSIONS)

        # A. Public Info (Hanya Baca)
        perms_read_only = {
            guild.default_role: discord.PermissionOverwrite(read_messages=True, send_messages=False),
            role_client: discord.PermissionOverwrite(read_messages=True, send_messages=False),
            role_team: discord.PermissionOverwrite(read_messages=True, send_messages=True),
            guild.me: discord.PermissionOverwrite(read_messages=True, send_messages=True)
        }

        # B. Client Lounge (Bisa Chat)
        perms_lounge = {
            guild.default_role: discord.PermissionOverwrite(read_messages=True, send_messages=False),
            role_client: discord.PermissionOverwrite(read_messages=True, send_messages=True),
            role_team: discord.PermissionOverwrite(read_messages=True, send_messages=True),
            guild.me: discord.PermissionOverwrite(read_messages=True, send_messages=True)
        }

        # C. Restricted Area (Rahasia)
        perms_secret = {
            guild.default_role: discord.PermissionOverwrite(read_messages=False),
            role_client: discord.PermissionOverwrite(read_messages=False), # CLIENT DIBLOKIR DISINI
            role_team: discord.PermissionOverwrite(read_messages=True, send_messages=True), # TEAM BOLEH MASUK
            guild.me: discord.PermissionOverwrite(read_messages=True)
        }

        # 3. TERAPKAN KE RUANGAN (CHANNELS)

        # --- ZONA 1: FRONT OFFICE ---
        cat1 = await self.get_or_create_category(guild, "ZONA 1: FRONT OFFICE")

        # Info Channels
        await self.get_or_create_channel(guild, cat1, "👋・welcome-rules", overwrites=perms_read_only)
        await self.get_or_create_channel(guild, cat1, "🚀・portfolio-showcase", overwrites=perms_read_only)
        await self.get_or_create_channel(guild, cat1, "📢・status-updates", overwrites=perms_read_only)

        # Chat Channel
        await self.get_or_create_channel(guild, cat1, "🤝・client-lounge", overwrites=perms_lounge)

        # --- ZONA 2: AUTOMATION (Rahasia) ---
        cat2 = await self.get_or_create_category(guild, "ZONA 2: AUTOMATION", overwrites=perms_secret)
        await self.get_or_create_channel(guild, cat2, "🔔・leads-notification")
        await self.get_or_create_channel(guild, cat2, "🐙・github-logs")
        await self.get_or_create_channel(guild, cat2, "📋・trello-updates")
        await self.get_or_create_channel(guild, cat2, "☁・server-monitor")

        # --- ZONA 3: KITCHEN (Rahasia) ---
        cat3 = await self.get_or_create_category(guild, "ZONA 3: KITCHEN", overwrites=perms_secret)
        await self.get_or_create_channel(guild, cat3, "💬・war-room")
        await self.get_or_create_channel(guild, cat3, "💻・backend-dev")
        await self.get_or_create_channel(guild, cat3, "🎨・frontend-ui")
        await self.get_or_create_channel(guild, cat3, "🔐・credentials")
        await self.get_or_create_channel(guild, cat3, "📅・sprint-planning")

        # 4. KASIH JABATAN KE PEMILIK (Anda)
        await ctx.author.add_roles(role_team)

        await ctx.send(
            "✅ **Setup Selesai!**\n"
            f"👑 Anda ({ctx.author.name}) otomatis menjadi **{role_team.name}**.\n"
            f"👤 Tamu baru otomatis menjadi **{role_client.name}**."
        )

    # ==========================================
    # BAGIAN 4: COMMAND MANAGEMENT TEAM
    # ==========================================
    @commands.command(name="add_team")
    @commands.has_permissions(administrator=True)
    async def add_team(self, ctx, member: discord.Member):
        """
        Mengangkat user menjadi Core Team (Admin Level).
        Cara pakai: !add_team @NamaTeman
        """
        guild = ctx.guild
        role_team = discord.utils.get(guild.roles, name="Core Team")
        role_client = discord.utils.get(guild.roles, name="Valued Client")

        if not role_team:
            return await ctx.send("❌ Role belum ada. Jalankan `!setup_server` dulu.")

        # 1. Tambah Role Team
        await member.add_roles(role_team)

        # 2. Hapus Role Client (Supaya rapi)
        if role_client in member.roles:
            await member.remove_roles(role_client)

        await ctx.send(f"🎉 Selamat! {member.mention} sekarang adalah bagian dari **Core Team** (Bisa akses Zona 2 & 3).")

    @commands.command(name="publish_guide")
    @commands.has_permissions(administrator=True)
    async def publish_guide(self, ctx):
        """Mengisi channel welcome-rules dengan penjelasan."""

        channel = discord.utils.get(ctx.guild.text_channels, name="👋・welcome-rules")
        if not channel:
            return await ctx.send("❌ Channel tidak ditemukan.")

        await channel.purge(limit=10)

        embed = discord.Embed(
            title="🏢 PETUNJUK KANTOR DIGITAL",
            description="Server ini menggunakan sistem akses otomatis.",
            color=0x2b2d31
        )
        if ctx.guild.icon:
            embed.set_thumbnail(url=ctx.guild.icon.url)

        embed.add_field(name="👤 CLIENT (Warna Emas)", value="Hanya bisa akses Zona 1 (Lounge & Info).", inline=False)
        embed.add_field(name="💻 CORE TEAM (Warna Biru)", value="Bisa akses Zona 2 (Automation) & Zona 3 (Dapur).", inline=False)
        embed.set_footer(text="Dev Studio System")

        await channel.send(embed=embed)
        await ctx.send(f"✅ Guide diposting di {channel.mention}")

async def setup(bot: commands.Bot):
    await bot.add_cog(Admin(bot))
