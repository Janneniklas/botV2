import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.members = True  # wichtig für join events
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Eingeloggt als {bot.user}")

@bot.event
async def on_member_join(member):
    # Kanal auswählen (hier erstes Textchannel auf dem Server)
    channel = member.guild.system_channel
    if channel is not None:
        await channel.send(f"Hi {member.mention}, willkommen auf **{member.guild.name}** 🎉! "
                           f"Du bist der {len(member.guild.members)}. User auf dem Server!")

bot.run("TOKEN")


