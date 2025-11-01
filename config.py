# config.py
import os

from dotenv import load_dotenv
from pydantic_settings import BaseSettings


load_dotenv()  # один раз при импорте


class Settings(BaseSettings):
    api_key: str = os.getenv("API_KEY")
    tg_key: str = os.getenv("TG_KEY")
    port: int = int(os.getenv("PORT", "443"))
    default_cities: list[str] = ["Москва", "Санкт-Петербург", "Сочи", "Игора"]
    default_city: str = "Санкт-Петербург"

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

    def validate(self):
        if not self.api_key:
            raise ValueError("API_KEY is required")
        if not self.tg_key:
            raise ValueError("TG_KEY is required")


settings = Settings()
settings.validate()
