import os
import discord
from discord.ext import commands, tasks

intents = discord.Intents.default()
intents.voice_states = True

bot = commands.Bot(command_prefix="!", intents=intents)

TOKEN = os.environ["DISCORD_TOKEN"]
VOICE_CHANNEL_ID = 123456789012345678


@bot.event
async def on_ready():
    print(f"Logged in: {bot.user}")
    if not keep_alive.is_running():
        keep_alive.start()


@tasks.loop(seconds=30)
async def keep_alive():
    channel = bot.get_channel(VOICE_CHANNEL_ID)
    if not channel or not isinstance(channel, discord.VoiceChannel):
        return

    voice_client = channel.guild.voice_client

    if voice_client is None:
        try:
            await channel.connect(self_deaf=True, self_mute=True)
        except Exception as exc:
            print(f"Connect error: {exc}")
    elif voice_client.channel.id != VOICE_CHANNEL_ID:
        await voice_client.move_to(channel)


bot.run(TOKEN)
