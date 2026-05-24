from weather import get_weather

city = "Тула"

data = get_weather(city)

if data is None:
    print("Ошибка получения данных")
else:
    print("ПОГОДА В ГОРОДЕ:", data["city"])
    print("Температура:", data["temp"], "°C")
    print("Ощущается как:", data["feels_like"], "°C")
    print("Влажность:", data["humidity"], "%")
    print("Погода:", data["weather"])