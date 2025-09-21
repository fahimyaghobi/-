import asyncio
from telethon import TelegramClient, functions
from datetime import datetime
import random
#اطلاعات مورد نیاز 
api_id = 27391707
api_hash = 'ef45595f304336e021b1e5fccdb89a82'
phone = '+989222501764'

client = TelegramClient('session_name', api_id, api_hash)
#ایموجی هم میتونید اضافه کنید
emojis = ["😈", "💀", "🔥", "🚬", "👑", "🤯", "🖤", "⚡", "😎", "🚀", "☠️"]

# تبدیل اعداد به اعداد یونیکد گنگ (Mathematical Double-Struck digits)
def to_double_struck(num_str):
    mapping = {
        '0':'𝟘','1':'𝟙','2':'𝟚','3':'𝟛','4':'𝟜',
        '5':'𝟝','6':'𝟞','7':'𝟟','8':'𝟠','9':'𝟡',':':':'
    }
    return ''.join(mapping.get(ch, ch) for ch in num_str)

# چند حالت فونت و افکت برای اسم
def fancy_name(name):
    # حالت 1: حروف بزرگ انگلیسی با اعداد دابل استراک
    return ''.join(chr(ord(c)+120000) if c.isalpha() else c for c in name)

async def main():
    await client.start(phone)
    print("Logged in!")

    while True:
        emoji = random.choice(emojis)
        now = datetime.now().strftime('%H:%M')
        double_struck_time = to_double_struck(now)

        # اسمت رو گنگ‌تر کنیم
        fancy_username = fancy_name("fahim yaghobi | ")

        new_name = f"{emoji} {fancy_username} 🕒 {double_struck_time}"
        try:
            await client(functions.account.UpdateProfileRequest(first_name=new_name))
            print(f"Updated name to: {new_name}")
        except Exception as e:
            print(f"Error updating name: {e}")
#میتوانید زمان را تغییر دهید
        await asyncio.sleep(10)

asyncio.run(main())
