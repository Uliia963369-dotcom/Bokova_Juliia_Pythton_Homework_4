"""
 Project_Blog — Веб-приложение «Социальная сеть / Блог»

Проверочная работа №4: блог на **FastAPI**, **SQLAlchemy (SQLite)** и **Jinja2**.

Функциональность

- Главная страница со списком постов (`/`)
- Просмотр отдельного поста (`/posts/{post_id}`) с увеличением счётчика просмотров (`views`)
- Комментарии к постам и форма добавления комментария
- Поиск постов по заголовку и содержимому (`/search`)
- Страница автора — отображаются только посты выбранного пользователя (`/users/{username}`)
- Создание новой публикации (`/posts/create`)
- REST API в формате JSON:
  1 `GET /api/posts` — список всех постов
  2 `GET /api/posts/{post_id}` — один пост по ID
- Обработка ошибки 404 («Пост не найден»)
- Страница со случайной цитатой (`/random_quote`)
- Подключение статики и минимальный CSS (`/static/styles.css`)


Project_Blog/
├── main.py
├── models.py
├── database.py
├── crud.py
├── init_db.py
├── requirements.txt
├── README.md
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── post.html
│   ├── create_post.html
│   ├── search.html
│   ├── user.html
│   └── quote.html
└── static/
    ├── styles.css
    └── images/
        └── placeholder.png
Используемые технологии

- Python 3
- FastAPI
- Uvicorn
- SQLAlchemy
- SQLite (`blog.db`)
- Jinja2
- Requests
- python-multipart

 Инструкция по запуску

1. Создать и активировать виртуальное окружение:

```bash
python -m venv .venv
```

Windows:
```powershell
.venv\Scripts\activate
```

macOS / Linux:
```bash
source .venv/bin/activate
```

2. Установить зависимости:

```bash
pip install -r requirements.txt
```

3. Инициализировать базу данных и заполнить тестовыми данными:

```bash
python init_db.py
```

4. Запустить приложение:

```bash
uvicorn main:app --reload
```

Также предусмотрен запуск через:

```bash
python main.py
```

5. Открыть приложение в браузере:

```text
http://127.0.0.1:8000
```

Основные маршруты

Метод  Маршрут Назначение 

 GET  `/`                          Главная страница со списком постов 
 GET  `/posts/{post_id}`           Страница поста и комментариев 
 GET  `/posts/create`              Форма создания нового поста 
 POST  `/posts/create`             Сохранение нового поста 
 POST  `/posts/{post_id}/comment`  Добавление комментария 
 GET  `/search?s=...`              Поиск постов 
 GET  `/users/{username}`          Посты конкретного автора
 GET  `/api/posts`                  Список постов в JSON 
 GET  `/api/posts/{post_id}`        Один пост в JSON 
 GET  `/random_quote`                Случайная цитата 

Примечание

При первом запуске перед стартом сервера  выполнить `python init_db.py`, 
чтобы создать файл `blog.db` и добавить тестовые записи.

"""