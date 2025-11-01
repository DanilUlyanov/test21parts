# weather/openweathermap.py
from datetime import datetime

import requests

from .models import WeatherData


class OpenWeatherMapClient:
    BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

    def __init__(self, api_key: str):
        self.api_key = api_key

    def get_weather(self, city: str) -> WeatherData | str:
        params = {
            "q": city,
            "appid": self.api_key,
            "units": "metric",
            "lang": "ru",
        }
        try:
            # ⚠️ Убран лишний пробел в URL!
            response = requests.get(self.BASE_URL, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()

            return WeatherData(
                city=city,
                description=data["weather"][0]["description"],
                temperature=data["main"]["temp"],
                humidity=data["main"]["humidity"],
                pressure=data["main"].get("grnd_level"),
                wind_speed=data["wind"]["speed"],
                sunset_time=datetime.fromtimestamp(data["sys"]["sunset"]),
            )
        except requests.exceptions.HTTPError:
            if response.status_code == 404:
                return f"❌ Город '{city}' не найден."
            return f"❌ Ошибка API: HTTP {response.status_code}"
        except requests.exceptions.RequestException as e:
            return f"❌ Ошибка сети: {e}"
        except KeyError as e:
            return f"❌ Некорректный ответ от API: {e}"
