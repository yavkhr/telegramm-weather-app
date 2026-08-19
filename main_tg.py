import asyncio
from datetime import datetime, timezone
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
import requests
from config import tg_bot_token, wt

bot = Bot(token=tg_bot_token)
dp = Dispatcher()

def describe_weather(code):
    if code == 800:
        return "Ясно", "☀️"
    if 801 <= code <= 802:
        return "Мінлива хмарність", "⛅"
    if 803 <= code <= 804:
        return "Хмарно", "☁️"
    if 200 <= code <= 232:
        return "Гроза", "⛈️"
    if 300 <= code <= 321:
        return "Мряка", "🌦️"
    if 500 <= code <= 504:
        return "Дощ", "🌧️"
    if code == 511:
        return "Крижаний дощ", "🌧️"
    if 520 <= code <= 531:
        return "Злива", "🌧️"
    if 600 <= code <= 602:
        return "Сніг", "🌨️"
    if 611 <= code <= 616:
        return "Мокрий сніг", "🌨️"
    if 620 <= code <= 622:
        return "Снігопад", "🌨️"
    if code == 711:
        return "Дим", "🌫️"
    if code == 721:
        return "Серпанок", "🌫️"
    if code == 741:
        return "Туман", "🌫️"
    if 731 <= code <= 761:
        return "Піщана буря", "🌫️"
    if code == 762:
        return "Вулканічний попіл", "🌫️"
    if code == 771:
        return "Шквал", "🌪️"
    if code == 781:
        return "Торнадо", "🌪️"
    return "Невідомо", "❓"

@dp.message(Command("start"))
async def start_command(message: types.Message):
    await message.reply("Привіт! Напиши мені назву міста")

@dp.message()
async def get_weather(message: types.Message):
    try:
        r = requests.get(
            f"https://api.openweathermap.org/data/2.5/weather?q={message.text}&units=metric&appid={wt}"
        )
        data = r.json()

        name = data["name"]
        main = data["main"]
        sys_info = data["sys"]
        tz = data.get("timezone", 0)
        desc_ru, icon = describe_weather(data["weather"][0]["id"])

        sunrise_dt = datetime.fromtimestamp(sys_info["sunrise"] + tz, timezone.utc)
        sunset_dt = datetime.fromtimestamp(sys_info["sunset"] + tz, timezone.utc)
        sunrise = sunrise_dt.strftime("%H:%M")
        sunset = sunset_dt.strftime("%H:%M")
        day_len = sunset_dt - sunrise_dt
        hours, minutes = divmod(day_len.total_seconds() // 60, 60)

        text = (
            f"Погода в місті: {name}\n"
            f"Температура: {main['temp']}°C\n"
            f"Відчувається як: {main['feels_like']}°C\n"
            f"Максимум: {main['temp_max']}°C\n"
            f"Мінімум: {main['temp_min']}°C\n"
            f"Вологість: {main['humidity']}%\n"
            f"Погода: {icon} {desc_ru}\n"
            f"Схід сонця: {sunrise}\n"
            f"Захід сонця: {sunset}\n"
            f"Тривалість дня: {int(hours)} ч {int(minutes)} хв"
        )
        await message.reply(text)
    except Exception as e:
        await message.reply(f"Помилка: {e}")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())