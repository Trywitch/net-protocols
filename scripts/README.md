# Служебные скрипты

Проект можно использовать как обычную Markdown-базу знаний. Скрипты нужны только
для повторного сбора данных и пересборки страниц.

| Файл | Назначение |
| --- | --- |
| `scrape.py` | Открывает сайт в Chromium через Playwright, переключает язык на русский и сохраняет обзор, шаги и таблицы пакетов в `_raw/`. |
| `build_docs.py` | Собирает Markdown-страницы, оглавление, карту связей, глоссарий и шпаргалку из `_raw/protocols.json`. |
| `check_links.py` | Проверяет, что все относительные ссылки в Markdown ведут на существующие файлы. |
| `check_pages.py` | Проверяет, что у каждой страницы протокола есть обязательные разделы и шаги. |

## Установка

```powershell
python -m pip install -r requirements.txt
python -m playwright install chromium
```

## Полный цикл

```powershell
python scripts/scrape.py        # ~5–10 минут, обновляет _raw/
python scripts/build_docs.py    # пересобирает все .md
python scripts/check_links.py
python scripts/check_pages.py
```

`scrape.py` можно ограничить первыми N протоколами:

```powershell
python scripts/scrape.py 5
```

Селекторы рассчитаны на версию сайта от 13.12.2026. Если вёрстка изменится,
их нужно обновить в `scrape.py`.
