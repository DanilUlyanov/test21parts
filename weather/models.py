# weather/models.py
from dataclasses import dataclass
from datetime import datetime


@dataclass
class WeatherData:
    city: str
    description: str
    temperature: float
    humidity: int
    pressure: int | None  # grnd_level может отсутствовать
    wind_speed: float
    sunset_time: datetime

    def to_message(self) -> str:
        pressure_str = f"{self.pressure} гПа" if self.pressure else "н/д"
        sunset_str = self.sunset_time.strftime("%H:%M")
        return (
            f"🌤 <b>Погода в {self.city}</b>\n"
            f"Описание: {self.description}\n"
            f"Температура: {self.temperature} °C\n"
            f"Влажность: {self.humidity} %\n"
            f"Давление: {pressure_str}\n"
            f"Скорость ветра: {self.wind_speed} м/с\n"
            f"Закат: {sunset_str}"
        )
