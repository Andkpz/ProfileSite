# ProfileSite

Двуязычное портфолио разработчика с техническим блогом. Посетитель может изучить проекты, переключиться между русским и английским, прочитать статью и связаться с автором через Telegram. Владелец управляет содержимым через Django Admin без пересборки сайта.

[Быстрый старт](#быстрый-старт) · [Контент](#управление-контентом) · [API](#api) · [Настройки](#настройки) · [Проверки](#проверки) · [Публикация](#публикация)

## Возможности

- Главная страница с проектами, услугами, навыками и тремя свежими статьями.
- Отдельные страницы проектов и публикаций. Переключатель RU/EN сохраняет текущий раздел.
- Markdown с таблицами и подсветкой кода через Pygments. Встроенный HTML отключён.
- Черновики, отложенная публикация, теги, обложки по URL и расчёт времени чтения для каждого языка.
- Серверный рендеринг, canonical, hreflang, Open Graph, динамические sitemap.xml и robots.txt.

## Архитектура

```mermaid
flowchart LR
  Browser[Браузер] --> Nuxt[Nuxt 4 / Vue 3]
  Nuxt --> Nitro[Nitro API]
  Nitro --> DRF[Django REST Framework]
  Editor[Редактор] --> Admin[Django Admin]
  Admin --> DB[(SQLite / PostgreSQL)]
  DRF --> DB
```

Nuxt получает данные с того же домена через Nitro. Адрес Django задаётся на сервере. Главная получает анонсы статей, а полный текст запрашивается при открытии конкретной публикации.

| Каталог | Назначение |
| --- | --- |
| `backend/config` | Настройки Django 5.2, маршруты и WSGI/ASGI |
| `backend/portfolio` | Модели, админка, API, миграции и тесты |
| `backend/portfolio/data` | Начальное содержимое портфолио |
| `backend/portfolio/fixtures` | Пример двуязычной статьи |
| `frontend/app` | Страницы, компоненты Vue, стили и типы |
| `frontend/server` | Обработчики Nitro, карта сайта и robots.txt |
| `compose.yaml` | Опциональный локальный PostgreSQL 17 |

## Быстрый старт

Проверенная среда — Python 3.12, Node.js 24 и npm. Для локального запуска достаточно SQLite. Откройте два терминала.

### 1. Клонирование и Django

```bash
git clone https://github.com/Andkpz/ProfileSite.git
cd ProfileSite/backend
```

Создайте и активируйте виртуальное окружение. В Windows PowerShell выполните

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

В Linux или macOS выполните

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Далее команды одинаковы для обеих систем.

```bash
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py collectstatic --noinput
python manage.py seed_portfolio
python manage.py createsuperuser
python manage.py runserver 127.0.0.1:8000
```

Команда `seed_portfolio` создаёт профиль и недостающие демонстрационные записи. Существующие правки сохраняются. Повторный запуск может вернуть намеренно удалённые примеры.

### 2. Nuxt

Во втором терминале из корня репозитория выполните

```bash
cd frontend
npm ci
npm run dev -- --host 127.0.0.1
```

Откройте [главную](http://127.0.0.1:3000/), [английскую версию](http://127.0.0.1:3000/en) или [админку](http://127.0.0.1:8000/admin/). Для входа используйте аккаунт, созданный командой `createsuperuser`.

## Управление контентом

В админке укажите имя пользователя Telegram в профиле. Заполните проекты, услуги и навыки. Для статьи добавьте заголовок, категорию, анонс и текст на двух языках. Укажите уникальный адрес, дату и время в UTC и поставьте галочку «Публиковать».

Пока нет доступных публикаций, ссылка в меню и блок на главной скрыты. При прямом запросе черновика сервер отвечает 404. После наступления даты публикации обновите страницу.

### Демонстрационная статья

Для новой базы один раз выполните из `backend` с активным окружением

```bash
python manage.py loaddata example_article
```

Откройте [пример на русском](http://127.0.0.1:3000/articles/django-nuxt-portfolio) или [на английском](http://127.0.0.1:3000/en/articles/django-nuxt-portfolio). При повторной загрузке возникнет конфликт уникального адреса. Если дата примера ещё не наступила, измените её в админке.

## API

Публичный API доступен для чтения. Базовый адрес Django при локальном запуске — `http://127.0.0.1:8000/api/v1`.

| GET | Ответ |
| --- | --- |
| `/portfolio/` | Профиль, проекты, услуги, навыки и анонсы |
| `/profile/` | Данные профиля |
| `/projects/`, `/projects/{slug}/` | Список проектов и отдельный проект |
| `/articles/`, `/articles/{slug}/` | Анонсы и статья с HTML на обоих языках |
| `/services/`, `/skills/` | Услуги и навыки |

Через Nuxt доступны `/api/portfolio` и `/api/articles/{slug}`. Пример проверки без браузера

```bash
curl http://127.0.0.1:3000/api/portfolio
```

## Настройки

Django читает переменные процесса. Файл [backend/.env.example](backend/.env.example) служит образцом. Для Nuxt в режиме разработки можно скопировать [frontend/.env.example](frontend/.env.example) в `frontend/.env`.

| Переменная | Назначение |
| --- | --- |
| `DJANGO_DEBUG` | Для публичного сервера установите `0` |
| `DJANGO_SECRET_KEY` | Уникальный секрет окружения, обязателен при выключенной отладке |
| `DJANGO_ALLOWED_HOSTS` | Имена хостов через запятую |
| `DJANGO_CSRF_TRUSTED_ORIGINS` | Доверенные источники с протоколом для админки |
| `NUXT_DJANGO_API_BASE` | Адрес Django с суффиксом `/api/v1`, доступный процессу Nuxt |
| `NUXT_PUBLIC_SITE_URL` | Публичный адрес для SEO и карты сайта |

### Локальный PostgreSQL

Из корня запустите `docker compose up -d db`. Compose поднимает только базу. В терминале Django до миграций установите переменные, например в PowerShell

```powershell
$env:POSTGRES_HOST="127.0.0.1"
$env:POSTGRES_PORT="5432"
$env:POSTGRES_DB="portfolio"
$env:POSTGRES_USER="portfolio"
$env:POSTGRES_PASSWORD="local-dev-password"
```

Затем выполните миграции и начальную настройку для новой базы. Переключение подключения не переносит записи из SQLite. Пароль из Compose предназначен только для локальной разработки.

## Проверки

В каталоге `backend` с активным окружением

```bash
python manage.py check
python manage.py collectstatic --noinput
python manage.py test
```

В каталоге `frontend` при работающем Django

```bash
npm run build
npm run preview
```

Перед предпросмотром освободите порт 3000, остановив сервер разработки Nuxt.

| Симптом | Что проверить |
| --- | --- |
| 503 на главной | Доступность Django, адрес API и наличие профиля после `seed_portfolio` |
| Missing staticfiles manifest entry | Повторите `collectstatic --noinput` |
| 404 на странице статей | Проверьте флаг публикации и дату в UTC |
| Карта сайта содержит localhost | Установите `NUXT_PUBLIC_SITE_URL` и перезапустите Nuxt |

## Публикация

Для запуска на сервере нужны два процесса приложения и постоянное хранилище данных. GitHub Pages не выполняет Django и серверную часть Nuxt.

1. Задайте переменные production-окружения, отключите отладку и настройте резервное копирование базы.
2. Выполните миграции, сборку статики и `python manage.py check --deploy`. Перенесите содержимое базы отдельно от Git.
3. В Linux запустите из `backend` команду `gunicorn config.wsgi:application --bind 127.0.0.1:8000`.
4. Из `frontend` выполните `npm ci`, `npm run build` и `npm start`. Передайте переменные среды запущенному процессу.
5. Настройте HTTPS на обратном прокси. Направьте `/admin/` и `/static/` в Django, остальные запросы в Nuxt. Сохраните заголовок Host и перезаписывайте X-Forwarded-Proto на прокси.
6. Включайте `DJANGO_TRUST_HTTPS_PROXY=1` только за доверенным прокси. Если TLS завершается на нём, а Nuxt обращается к закрытому Django по HTTP, задайте `DJANGO_SECURE_SSL_REDIRECT=0` и обеспечьте перенаправление HTTP на HTTPS на внешнем прокси.

Локальные базы, виртуальные окружения, зависимости, секреты и результаты сборки исключены из Git.
