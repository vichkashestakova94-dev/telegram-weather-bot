"""Weather service using Open-Meteo API (free, no API key)."""

import asyncio
from dataclasses import dataclass

import aiohttp

# Open-Meteo weather code -> short Russian description
# https://open-meteo.com/en/docs#api-documentation (WMO codes)
WEATHER_DESCRIPTIONS: dict[int, str] = {
    0: "ясно",
    1: "преимущественно ясно",
    2: "переменная облачность",
    3: "пасмурно",
    45: "туман",
    48: "изморозь",
    51: "морось",
    53: "морось",
    55: "морось",
    61: "дождь",
    63: "дождь",
    65: "сильный дождь",
    66: "ледяной дождь",
    67: "сильный ледяной дождь",
    71: "снег",
    73: "снег",
    75: "сильный снег",
    77: "снежные зёрна",
    80: "ливень",
    81: "ливень",
    82: "сильный ливень",
    85: "снегопад",
    86: "сильный снегопад",
    95: "гроза",
    96: "гроза с градом",
    99: "сильная гроза с градом",
}


@dataclass
class WeatherCurrent:
    """Current weather for a location."""

    temperature: float
    apparent_temperature: float
    humidity: int
    wind_speed: float
    weather_code: int
    description: str


def _weather_description(code: int) -> str:
    return WEATHER_DESCRIPTIONS.get(code, "без данных")


async def fetch_weather(lat: float, lon: float) -> WeatherCurrent:
    """
    Fetch current weather from Open-Meteo API.
    Raises on network/API errors; caller should handle and show user-friendly message.
    """
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": lat,
        "longitude": lon,
        "current": [
            "temperature_2m",
            "relative_humidity_2m",
            "apparent_temperature",
            "weather_code",
            "wind_speed_10m",
        ],
    }
    timeout = aiohttp.ClientTimeout(total=10)
    async with aiohttp.ClientSession(timeout=timeout) as session:
        async with session.get(url, params=params) as resp:
            resp.raise_for_status()
            data = await resp.json()
    current = data["current"]
    code = int(current["weather_code"])
    return WeatherCurrent(
        temperature=float(current["temperature_2m"]),
        apparent_temperature=float(current["apparent_temperature"]),
        humidity=int(current["relative_humidity_2m"]),
        wind_speed=float(current["wind_speed_10m"]),
        weather_code=code,
        description=_weather_description(code),
    )


def format_weather_message(city_name: str, w: WeatherCurrent) -> str:
    """Format current weather as a single Telegram message."""
    return (
        f"Погода в {city_name}\n\n"
        f"Температура: {w.temperature:+.1f} °C\n"
        f"Ощущается: {w.apparent_temperature:+.1f} °C\n"
        f"Влажность: {w.humidity}%\n"
        f"Ветер: {w.wind_speed:.1f} м/с\n"
        f"Условия: {w.description}"
    )
