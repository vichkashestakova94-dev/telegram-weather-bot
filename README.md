# Telegram-бот погоды

Бот показывает текущую погоду по выбранному российскому городу. По команде /start отображаются кнопки с городами; при нажатии на город приходит прогноз из открытого API [Open-Meteo](https://open-meteo.com/) (без API-ключа).

## Требования

- Python 3.11+
- Токен бота от [@BotFather](https://t.me/BotFather)

## Установка

1. Клонируйте репозиторий и перейдите в каталог проекта.

2. Создайте виртуальное окружение и установите зависимости:

   ```bash
   python -m venv .venv
   .venv\Scripts\activate   # Windows
   # или: source .venv/bin/activate   # Linux/macOS
   pip install -r requirements.txt
   ```

3. Получите токен бота:
   - Откройте [@BotFather](https://t.me/BotFather) в Telegram.
   - Отправьте команду `/newbot` и следуйте подсказкам (имя и username бота).
   - Скопируйте выданный токен.

4. Создайте файл `.env` на основе примера и подставьте свой токен:

   ```bash
   copy .env.example .env   # Windows
   # или: cp .env.example .env   # Linux/macOS
   ```

   В `.env` должно быть:
   ```
   BOT_TOKEN=ваш_токен_от_BotFather
   ```

## Запуск

Из корня проекта (с активированным виртуальным окружением):

```bash
python -m bot.main
```

После запуска откройте бота в Telegram, нажмите **Старт** (/start) и выберите город из кнопок.

## Структура проекта

- `bot/main.py` — точка входа, запуск polling
- `bot/config.py` — конфигурация и список городов с координатами
- `bot/handlers/` — обработчики команд и сообщений (/start, выбор города)
- `bot/keyboards.py` — клавиатура с кнопками городов
- `bot/services/weather.py` — запрос к Open-Meteo и форматирование ответа

Погода берётся из открытого API [Open-Meteo](https://open-meteo.com/), регистрация и API-ключ не требуются.

## Git

Правила работы с Git и GitHub — в [docs/GIT.md](docs/GIT.md).
