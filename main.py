import discord
from discord.ext import commands
import os

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="/", intents=intents)

@bot.event
async def on_ready():
    await bot.tree.sync()
    print("🤖 Paraná RP online com sucesso!")

@bot.tree.command(name="ping", description="Verifica se o bot está online")
async def ping(interaction: discord.Interaction):
    await interaction.response.send_message(
        "🏓 Pong! Paraná RP ativo."
    )


bot.run(os.getenv("DISCORD_TOKEN"))
