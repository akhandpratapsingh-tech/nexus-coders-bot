import discord
from discord.ext import commands
import os
import json
import random
from dotenv import load_dotenv

load_dotenv()

intents = discord.Intents.default()
intents.message_content = True
intents.members = True
intents.reactions = True

bot = commands.Bot(command_prefix="!", intents=intents, help_command=None)

XP_FILE = "users.json"

def load_users():
    if os.path.exists(XP_FILE):
        with open(XP_FILE, "r") as f:
            return json.load(f)
    return {}

def save_users(users):
    with open(XP_FILE, "w") as f:
        json.dump(users, f, indent=4)

@bot.event
async def on_ready():
    print(f"✅ Bot is online as {bot.user}")

# Auto Welcome
@bot.event
async def on_member_join(member):
    channel = discord.utils.get(member.guild.text_channels, name="welcome")
    if channel:
        embed = discord.Embed(title=f"🎉 Welcome to Nexus Coders!", color=0x00ff88)
        embed.description = "```!commands``` se saari commands dekh sakte ho"
        await channel.send(embed=embed)

# XP System
@bot.event
async def on_message(message):
    if message.author.bot: return
    users = load_users()
    uid = str(message.author.id)
    if uid not in users:
        users[uid] = {"xp": 0, "level": 1}
    users[uid]["xp"] += random.randint(10, 20)
    if users[uid]["xp"] >= users[uid]["level"] * 120:
        users[uid]["level"] += 1
        await message.channel.send(f"🎉 {message.author.mention} leveled up to **Level {users[uid]['level']}**!")
    save_users(users)
    await bot.process_commands(message)

# ==================== ALL COMMANDS ====================
@bot.command()
async def commands(ctx):
    embed = discord.Embed(title="📋 Nexus Coders - All Commands", color=0x7289da)
    
    embed.add_field(name="🤖 AI", value="`!ai <question>`", inline=False)
    embed.add_field(name="🎮 Games", value="`!game truth`\n`!game thisorthat`\n`!game never`\n`!game riddle`", inline=False)
    embed.add_field(name="💻 Coding", value="`!roles`\n`!collab`\n`!challenge`\n`!run <code>`\n`!repo <link>`", inline=False)
    embed.add_field(name="📊 Profile", value="`!profile`\n`!leaderboard`", inline=False)
    embed.add_field(name="Utility", value="`!ping`\n`!commands`\n`!help`", inline=False)
    
    embed.set_footer(text="Total Commands: 15+ | More coming soon!")
    await ctx.send(embed=embed)

# Other Commands (short help)
@bot.command()
async def help(ctx):
    await ctx.send("**Saari commands dekhne ke liye type karo:** `!commands`")

@bot.command()
async def ping(ctx):
    await ctx.send(f"🏓 Pong! `{round(bot.latency*1000)}ms`")

# Reaction Roles (existing)
@bot.command()
async def roles(ctx):
    embed = discord.Embed(title="🎯 Select Your Languages", description="React karke role lo", color=0x7289da)
    embed.add_field(name="Languages", value="🐍 Python\n🟦 JavaScript\n☕ Java\n🔷 C++\n🦀 Rust\n🔴 Go", inline=False)
    msg = await ctx.send(embed=embed)
    await msg.add_reaction("🐍")
    await msg.add_reaction("🟦")
    await msg.add_reaction("☕")
    await msg.add_reaction("🔷")
    await msg.add_reaction("🦀")
    await msg.add_reaction("🔴")

bot.run(os.getenv("TOKEN"))