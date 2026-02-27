# Правила работы с Git и GitHub

## Учётные данные

- **GitHub PAT (Personal Access Token):** хранить в `.cursor/rules/git.mdc` или в переменных окружения. Не коммитить в репозиторий.
- Использовать для: push, pull, clone приватных репозиториев, API GitHub.
- При `git push` / `git pull`: логин — GitHub-username, пароль — PAT.

## Правила работы с Git

1. **Перед коммитом:** проверять `git status` и `git diff`.
2. **Сообщения коммитов:** осмысленные, на русском или английском, в повелительном наклонении (например: «Добавить авторизацию», «Fix login redirect»).
3. **Ветки:** осмысленные имена (`feature/auth`, `fix/header`, `docs/readme`).
4. **Перед push:** выполнять `git pull --rebase` (или `git pull`), чтобы не создавать лишних merge-коммитов.
5. **Работа с удалённым репозиторием:** при необходимости использовать токен вместо пароля при `git push` / `git pull`.

## Настройка Git с токеном (один раз)

```bash
# Сохранить учётные данные в диспетчере учётных данных Windows
git config --global credential.helper manager

# При первом push Git запросит логин и пароль — пароль = PAT
```

## Типичные команды

| Команда | Описание |
|--------|----------|
| `git status` | Состояние рабочей директории и индекса |
| `git add .` / `git add <файл>` | Добавить в индекс |
| `git commit -m "сообщение"` | Создать коммит |
| `git push -u origin <ветка>` | Первый push ветки, задать upstream |
| `git pull --rebase` | Подтянуть изменения с перебазированием |
| `git branch -M main` | Переименовать текущую ветку в main |

## Репозиторий проекта

- **URL:** https://github.com/vichkashestakova94-dev/telegram-weather-bot  
- **Ветка по умолчанию:** `main`
