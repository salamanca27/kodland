import discord
import random
reciclaje = ("una matera, con una botella y rodeandola de tapas",
"una piña con carton de huevos","un arbol con cubetas de huevo  ")
from discord.ext import commands
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='$', intents=intents)
@bot.event
async def on_ready():
        print(f'Ha iniciado sesión como {bot.user}')
@bot.command()
async def idea(ctx):
        idea = random.choice(reciclaje)
        await ctx.send("prueba con hacer "+idea)
bot.run("token")