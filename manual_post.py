import os
import discord
import asyncio
from dotenv import load_dotenv
from daily_store import GetPendingPosts, ClearPendingPosts
from daily_formatter import FormatDailyDocument

# Load environment variables
load_dotenv(override=True)

TOKEN = os.getenv("DISCORD_TOKEN")
CHANNEL_ID = int(os.getenv("DISCORD_CHANNEL_ID", "0").strip())

print(f"DEBUG: Using Channel ID: {CHANNEL_ID}")

if not TOKEN or CHANNEL_ID == 0:
    print("Lỗi: Thiếu cấu hình DISCORD_TOKEN hoặc DISCORD_CHANNEL_ID trong .env")
    exit(1)

intents = discord.Intents.default()
client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f"🤖 Đã đăng nhập: {client.user}")
    channel = client.get_channel(CHANNEL_ID)
    
    if not channel:
        print(f"❌ Lỗi: Không tìm thấy kênh với ID {CHANNEL_ID}. Hãy kiểm tra lại quyền của bot hoặc ID.")
        await client.close()
        return

    posts = GetPendingPosts()
    if not posts:
        print("📭 Không có bài viết nào đang chờ để gửi.")
    else:
        print(f"🚀 Đang gửi {len(posts)} bài viết tổng hợp...")
        
        try:
            doc = FormatDailyDocument(posts)
            
            # Discord limit is 2000 chars per message
            if len(doc) <= 2000:
                await channel.send(doc)
            else:
                # Split by lines to avoid breaking words, but simple chunking for now
                # A better approach is to split by posts, but FormatDailyDocument returns a single string.
                # Let's verify FormatDailyDocument later, for now just safe split.
                lines = doc.split('\n')
                chunk = ""
                for line in lines:
                    if len(chunk) + len(line) + 1 > 2000:
                        await channel.send(chunk)
                        chunk = ""
                    chunk += line + "\n"
                if chunk:
                    await channel.send(chunk)
            
            ClearPendingPosts()
            print("✅ Đã gửi thành công!")
        except Exception as e:
            print(f"❌ Lỗi khi gửi tin: {e}")

    await client.close()

if __name__ == "__main__":
    try:
        client.run(TOKEN)
    except Exception as e:
        print(f"Lỗi chạy script: {e}")
