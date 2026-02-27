"""Bot configuration and list of Russian cities with coordinates for Open-Meteo API."""

import os
from dataclasses import dataclass

from dotenv import load_dotenv

load_dotenv()

# Cities: name (display) -> (latitude, longitude)
CITIES: dict[str, tuple[float, float]] = {
    "Москва": (55.7558, 37.6173),
    "Санкт-Петербург": (59.9343, 30.3351),
    "Казань": (55.8304, 49.0661),
    "Новосибирск": (55.0084, 82.9357),
    "Екатеринбург": (56.8389, 60.6057),
    "Нижний Новгород": (56.2965, 44.0065),
    "Самара": (53.1959, 50.1002),
    "Ростов-на-Дону": (47.2357, 39.7015),
    "Краснодар": (45.0353, 38.9753),
    "Воронеж": (51.6720, 39.1843),
    "Волгоград": (48.7080, 44.5133),
    "Уфа": (54.7388, 55.9721),
    "Красноярск": (56.0153, 92.8932),
    "Сочи": (43.6028, 39.7342),
}


@dataclass(frozen=True)
class Config:
    """Bot configuration."""

    bot_token: str

    @classmethod
    def from_env(cls) -> "Config":
        token = os.getenv("BOT_TOKEN")
        if not token:
            raise ValueError(
                "BOT_TOKEN is not set. Create a bot via @BotFather and set BOT_TOKEN in .env"
            )
        return cls(bot_token=token.strip())
