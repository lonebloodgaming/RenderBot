import os
import discord
from discord.ext import commands
from flask import Flask
import threading

# =========================
# ENV VARIABLES
# =========================
TOKEN = os.getenv("DISCORD_TOKEN")
GUILD_ID = int(os.getenv("GUILD_ID"))

# =========================
# DISCORD BOT SETUP
# =========================
intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)

# =========================
# FLASK APP (RENDER NEEDS THIS)
# =========================
app = Flask(__name__)

@app.route("/")
def home():
    return "✅ Discord bot is running on Render!"

def run_web():
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)

# =========================
# BOT READY EVENT
# =========================
@bot.event
async def on_ready():
    print(f"✅ Logged in as {bot.user}")

    try:
        guild = discord.Object(id=GUILD_ID)
        bot.tree.copy_global_to(guild=guild)
        await bot.tree.sync(guild=guild)
        print("✅ Slash commands synced")
    except Exception as e:
        print("❌ Slash command sync failed:", e)

# =========================
# SLASH COMMANDS
# =========================
@bot.tree.command(name="slots", description="Check available slots")
async def slots(interaction: discord.Interaction):
    await interaction.response.send_message(
        "❌ No team registered",
        ephemeral=True
    )

@bot.tree.command(name="open", description="Open registrations")
async def open_cmd(interaction: discord.Interaction):
    # IMPORTANT: prevents 'application did not respond'
    await interaction.response.defer(ephemeral=True)

    # ---- your logic can go here ----

    await interaction.followup.send(
        "✅ Registrations are now OPEN!"
    )

@bot.tree.command(name="register", description="Register a team")
async def register(interaction: discord.Interaction):
    await interaction.response.send_message(
        "❌ Registration is currently closed",
        ephemeral=True
    )

# =========================
# START EVERYTHING
# =========================
if __name__ == "__main__":
    threading.Thread(target=run_web).start()
    bot.run(TOKEN)