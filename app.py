import discord
from discord.ext import commands
import dotenv
import os

dotenv.load_dotenv()

intents = discord.Intents.all()
bot = commands.Bot(command_prefix='!', intents=intents, help_command=None)

@bot.event
async def on_ready():
    print(f'Pomyslnie zalogowano jako {bot.user} ')

for filename in os.listdir('./commands'):
    if filename.endswith('.py'):
        bot.load_extension(f'commands.{filename[:-3]}')

bot.run(dotenv.find_dotenv()['TOKEN'])
