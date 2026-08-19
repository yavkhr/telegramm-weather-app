from config import wt
from datetime import datetime, timezone
import sys
import requests

sys.stdout.reconfigure(encoding="utf-8")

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

def get_weather(city, wt):
    try:
        r = requests.get(
            f"https://api.openweathermap.org/data/2.5/weather?q={city}&units=metric&appid={wt}"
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

        print(f"Погода в місті: {name}")
        print(f"Температура: {main['temp']}°C")
        print(f"Відчувається як: {main['feels_like']}°C")
        print(f"Максимум: {main['temp_max']}°C")
        print(f"Мінімум: {main['temp_min']}°C")
        print(f"Вологість: {main['humidity']}%")
        print(f"Погода: {icon} {desc_ru}")
        print(f"Схід сонця: {sunrise}")
        print(f"Захід сонця: {sunset}")
        print(f"Тривалість дня: {int(hours)} ч {int(minutes)} хв")
    except Exception as e:
        print(e)
        print("Помилка")

def main():
    city = input("Місто: ")
    weather = get_weather(city, wt)

if __name__ == '__main__':
    main()