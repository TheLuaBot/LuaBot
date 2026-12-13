import discord
from discord.ext import commands
from discord import app_commands
import random

intents = discord.Intents.default()
intents.members = True

bot = commands.Bot(command_prefix='+', intents=intents)

@bot.tree.command(name="ship", description="[Roleplay] Vamos ver se temos um casal na área!")
@app_commands.describe(user1="Primeiro usuário", user2="Segundo usuário")
async def ship_lindo(
    interaction: discord.Interaction,
    user1: discord.Member,
    user2: discord.Member
):
    if user1 == user2:
        await interaction.response.send_message(
            "❌ Escolha dois usuários diferentes!",
            ephemeral=True
        )
        return

    chance = random.randint(1, 100)

    if chance <= 30:
        mensagem = "Vixi, parece que o amor não tá no ar hoje. ;-;"
    else:
        mensagem = "💖 Ohnn, que casal mais lindo! Nunca vi um casal tão lindo juntos pra eu poder morder 🐶"

    await interaction.response.send_message(
        f"{mensagem}\n{user1.mention} + {user2.mention} = **{chance}%**"
    )