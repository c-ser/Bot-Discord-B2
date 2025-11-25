import discord
from discord.ext import commands
import asyncio
import os
import config


# ---------------------------
# CONFIGURATION DES INTENTS
# ---------------------------
intents = discord.Intents.default()
intents.message_content = True

# ---------------------------
# INITIALISATION DU BOT
# ---------------------------
bot = commands.Bot(
    command_prefix=config.PREFIX,
    intents=intents
)


# ---------------------------
# ÉVÉNEMENT : BOT CONNECTÉ
# ---------------------------
@bot.event
async def on_ready():
    print(f"Bot connecté en tant que : {bot.user.name}")
    print("Le bot est prêt.")


# ---------------------------
# CHARGEMENT AUTOMATIQUE DES COGS
# ---------------------------
async def load_cogs():
    for filename in os.listdir("./cogs"):
        if filename.endswith(".py"):
            await bot.load_extension(f"cogs.{filename[:-3]}")
            print(f"Cog chargé : {filename}")


# ---------------------------
# LANCEMENT DU BOT
# ---------------------------
async def main():
    async with bot:
        await load_cogs()
        await bot.start(config.TOKEN)


if __name__ == "__main__":
    asyncio.run(main())
