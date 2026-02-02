import discord
import os
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")

class SetupClient(discord.Client):
    async def on_ready(self):
        print(f"\n✅ Đã đăng nhập thành công với bot: {self.user} (ID: {self.user.id})")
        print("="*50)
        
        if not self.guilds:
            print("⚠️  Bot chưa tham gia server nào cả!")
            print("👉 Hãy mời bot vào server bằng link sau:")
            print(f"https://discord.com/api/oauth2/authorize?client_id={self.user.id}&permissions=2147483648&scope=bot")
        else:
            print(f"Bot đang có mặt tại {len(self.guilds)} server:\n")
            for guild in self.guilds:
                print(f"🏰 Server: {guild.name} (ID: {guild.id})")
                print("   Danh sách kênh chat (Text Channels):")
                
                text_channels = [c for c in guild.channels if isinstance(c, discord.TextChannel)]
                
                if not text_channels:
                    print("   ❌ Không tìm thấy kênh chat nào bot có quyền truy cập.")
                
                for channel in text_channels:
                    # Check permissions
                    perms = channel.permissions_for(guild.me)
                    status = "✅ OK" if perms.send_messages and perms.view_channel else "❌ Thiếu quyền"
                    print(f"   - [{status}] {channel.name} : {channel.id}")
                print("-" * 30)

        print("="*50)
        print("Sau khi chọn được ID kênh, hãy copy và dán vào file .env dòng DISCORD_CHANNEL_ID=...")
        await self.close()

intents = discord.Intents.default()
client = SetupClient(intents=intents)

if __name__ == "__main__":
    if not TOKEN:
        print("Lỗi: Không tìm thấy DISCORD_TOKEN trong file .env")
    else:
        try:
            client.run(TOKEN)
        except Exception as e:
            print(f"Lỗi khi chạy bot: {e}")
