import os
import asyncio
import feedparser
import discord
import pytz
from datetime import datetime
from dotenv import load_dotenv

from rss_sources import RSS_FEEDS
from storage import IsPosted, MarkPosted
from daily_store import AddPost, GetPendingPosts, ClearPendingPosts
from daily_formatter import FormatDailyDocument
from utils import CleanText

# Load environment variables
load_dotenv()

# Configuration
TOKEN = os.getenv("DISCORD_TOKEN")
CHANNEL_ID = int(os.getenv("DISCORD_CHANNEL_ID", "0"))
FETCH_INTERVAL = int(os.getenv("FETCH_INTERVAL", 900))
DAILY_POST_HOUR = int(os.getenv("DAILY_POST_HOUR", 8))
TIMEZONE = os.getenv("TIMEZONE", "Asia/Ho_Chi_Minh")

# Initialize Discord Client
intents = discord.Intents.default()
# Intents.messages is required to send messages? No, default includes sending.
# But good practice to enable what's needed.
bot = discord.Client(intents=intents)

async def FetchRssJob():
    """
    Background task to fetch RSS feeds periodically.
    """
    await bot.wait_until_ready()
    
    while not bot.is_closed():
        print(f"[{datetime.now()}] Fetching RSS feeds...")
        for feedUrl in RSS_FEEDS:
            try:
                feed = feedparser.parse(feedUrl)
                
                # Check if feed has entries
                if not feed.entries:
                    continue

                for entry in feed.entries[:5]:
                    postId = entry.get("id", entry.link)

                    if IsPosted(postId):
                        continue
                    
                    print(f"Processing new post: {entry.title}")

                    # Use simple text cleaning/truncation instead of AI summary
                    summary = CleanText(entry.get("summary", ""))

                    AddPost({
                        "title": entry.title,
                        "link": entry.link,
                        "summary": summary
                    })

                    MarkPosted(postId)
                    # Sleep briefly to avoid rate limits or blocking too long
                    await asyncio.sleep(2)
            except Exception as e:
                print(f"Error processing feed {feedUrl}: {e}")
                
        await asyncio.sleep(FETCH_INTERVAL)

async def DailyPostJob():
    """
    Background task to post the daily digest at a specific hour.
    """
    await bot.wait_until_ready()
    channel = bot.get_channel(CHANNEL_ID)
    
    if not channel:
        print(f"Error: Channel with ID {CHANNEL_ID} not found. DailyPostJob will not run correctly.")
        return

    tz = pytz.timezone(TIMEZONE)

    while not bot.is_closed():
        now = datetime.now(tz)

        if now.hour == DAILY_POST_HOUR:
            try:
                posts = GetPendingPosts()
                if posts:
                    print(f"Sending daily digest with {len(posts)} posts.")
                    doc = FormatDailyDocument(posts)
                    await channel.send(doc)
                    ClearPendingPosts()
                else:
                    print("No posts to send for daily digest.")
            except Exception as e:
                print(f"Error in DailyPostJob: {e}")
            
            # Sleep for an hour to avoid repeating in the same hour
            await asyncio.sleep(3600)
        else:
            # Check every minute
            await asyncio.sleep(60)

@bot.event
async def on_ready():
    """
    Event handler for when the bot is ready.
    """
    print(f"🤖 Logged in as {bot.user}")
    bot.loop.create_task(FetchRssJob())
    bot.loop.create_task(DailyPostJob())

if __name__ == "__main__":
    if not TOKEN:
        print("Error: DISCORD_TOKEN not found in environment variables.")
    else:
        bot.run(TOKEN)
