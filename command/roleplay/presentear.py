#      COMANDO ILIMITADO!!
#   
#   COMANDO VÁLIDO ATÉ DIA 29/12/26 ÀS 00:00!!
#
#

import discord
from discord.ext import commands
from discord import app_commands
import random

intents = discord.Intents.default()
intents.members = True

bot = commands.Bot(command_prefix='+', intents=intents)

@bot.tree.command(name="presentear", description="[Natal] Presenteie alguma pessoa de seu servidor!")
async def presente_legal(interaction: discord.Interaction, user: discord.Member):

    presentes = ["PS5 + GTA VI", "Gorro de Natal", "Porsche 0 Km"]

    if random.choice in presentes == "PS5 + GTA VI":
        await interaction.response.send_message(f"Meu Deus!!! Você ganhou um {random.choice}!!! A PESSOA QUE TE DEU É LEGAL DMS HEIN, agradeça ela, ou eu te mordo >:3 (Presente fictício)")

    if random.choice in presentes == "Porsche 0 Km":
        await interaction.response.send_message(f"Meu Deus!!! Você ganhou um {random.choice}!! JÁ DÁ A VOLTA PELO MUNDO E AGRADEÇA A ELA >:3")