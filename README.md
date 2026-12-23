<div align="center">

# 🚀 OpenJSON

**Учебный REST API, на котором можно по-настоящему тренироваться**

Регистрация, JWT-авторизация, посты, права доступа, пагинация и лимиты запросов — всё как в боевом проекте, только проще.

[Быстрый старт](#-быстрый-старт) · [Эндпоинты](#-эндпоинты) · [Примеры](#-примеры) · [Участие](#-участие-в-проекте)

</div>

---

## 💡 Зачем это нужно

Вы учите `fetch`, `axios` или `requests` и хотите на чём-то тренироваться? OpenJSON — это API в духе [JSONPlaceholder](https://jsonplaceholder.typicode.com/), который вы запускаете у себя.

Главное отличие: **ваши изменения действительно сохраняются**. Создали пост — он появился в базе. Удалили — его больше нет.

| Что вы отработаете | Как |
|---|---|
| CRUD-запросы | `GET`, `POST`, `PUT`, `PATCH`, `DELETE` на постах |
| Авторизацию | Регистрация, access- и refresh-токены |
| Права доступа | Редактировать пост может только автор (или администратор) |
| Пагинацию | По 20 записей на страницу |
| Обработку ошибок | Настоящие `400`, `401`, `403`, `404`, `429` |

## ⚡ Быстрый старт

Нужны **Python 3.12+** и **Git**.

**1. Клонируйте проект и установите зависимости**

```bash
git clone https://github.com/shaxruxpirimbetov/OpenJSON.git
cd OpenJSON

python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

**2. Создайте файл `.env` в корне проекта**

```env
SECRET_KEY=замените-на-свою-длинную-случайную-строку-минимум-32-символа
ALLOWED_HOSTS=127.0.0.1,localhost
DEBUG=True
```

**3. Подготовьте базу и запустите сервер**

```bash
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```

API доступен по адресу **`http://127.0.0.1:8000`** 🎉

**4. (По желанию) Загрузите 50 демо-постов**

```bash
python manage.py shell -c "import json; from apps.user.models import User; from apps.post.models import Post; u = User.objects.get_or_create(username='demo_author')[0]; Post.objects.bulk_create([Post(user=u, **p) for p in json.load(open('mocdata.json', encoding='utf-8'))])"
```

Хотите админ-панель (`/admin/`)? Выполните `python manage.py createsuperuser`.

> ⚠️ Проект предназначен для обучения и локального запуска. Не используйте настоящие пароли и не открывайте сервер в интернет без дополнительной настройки безопасности.

## 📚 Эндпоинты

> Слеш в конце адреса обязателен: `/api/post/`, а не `/api/post`.

### 🔐 Авторизация

| Метод | Адрес | Описание | Токен |
|---|---|---|:---:|
| `POST` | `/api/user/` | Регистрация | — |
| `POST` | `/api/token/` | Получить access и refresh | — |
| `POST` | `/api/refresh/` | Обновить access | — |

Access-токен живёт **5 часов**, refresh — **1 день**. Токен передаётся в заголовке:

```
Authorization: Bearer <access>
```

### 📝 Посты

| Метод | Адрес | Описание | Токен |
|---|---|---|:---:|
| `GET` | `/api/post/` | Список постов | — |
| `GET` | `/api/post/{id}/` | Один пост | — |
| `POST` | `/api/post/` | Создать пост | ✅ |
| `PUT` `PATCH` | `/api/post/{id}/` | Изменить пост | ✅ автор |
| `DELETE` | `/api/post/{id}/` | Удалить пост | ✅ автор |

| Поле | Тип | Правила |
|---|---|---|
| `title` | строка | 3–64 символа |
| `content` | строка | 3–500 символов |
| `is_publish` | boolean | обязательное; `false` — черновик, виден только автору и администратору |

### 👤 Пользователи

| Метод | Адрес | Описание | Доступ |
|---|---|---|---|
| `GET` | `/api/user/me/` | Мой профиль | с токеном |
| `GET` | `/api/user/{id}/` | Профиль по ID | владелец или администратор |
| `PUT` `PATCH` | `/api/user/{id}/` | Изменить `first_name`, `last_name`, `email` | владелец или администратор |
| `GET` | `/api/user/` | Все пользователи | администратор |

## 🧪 Примеры

### curl

```bash
# 1. Регистрация
curl -X POST http://127.0.0.1:8000/api/user/ \
  -H "Content-Type: application/json" \
  -d '{"username": "demo", "password": "demo-pass-123"}'

# 2. Получение токенов
curl -X POST http://127.0.0.1:8000/api/token/ \
  -H "Content-Type: application/json" \
  -d '{"username": "demo", "password": "demo-pass-123"}'

# 3. Создание поста (подставьте свой access)
curl -X POST http://127.0.0.1:8000/api/post/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <access>" \
  -d '{"title": "Мой первый пост", "content": "Привет, OpenJSON!", "is_publish": true}'
```

### JavaScript

```js
const API = "http://127.0.0.1:8000/api";

const res = await fetch(`${API}/post/`);
const data = await res.json();

console.log(data.results);
```

### Python

```python
import requests

API = "http://127.0.0.1:8000/api"

tokens = requests.post(f"{API}/token/", json={
    "username": "demo",
    "password": "demo-pass-123",
}).json()

res = requests.post(
    f"{API}/post/",
    headers={"Authorization": f"Bearer {tokens['access']}"},
    json={"title": "Из Python", "content": "Это было легко!", "is_publish": True},
)
print(res.status_code, res.json())
```

### Ответ со списком постов

```json
{
  "count": 1,
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 1,
      "user": { "first_name": "", "last_name": "", "username": "demo" },
      "title": "Мой первый пост",
      "content": "Привет, OpenJSON!",
      "is_publish": true,
      "is_active": true,
      "created_at": "2026-12-23T08:06:19.180559Z",
      "updated_at": "2026-12-23T08:06:19.180580Z"
    }
  ]
}
```

Следующая страница: `/api/post/?page=2`.

## 🚦 Лимиты запросов

| Кто | Лимит |
|---|---|
| Без токена | 10 запросов в минуту |
| С токеном | 100 запросов в минуту |

Получили `429 Too Many Requests`? Подождите немного — это тоже полезный навык 😉

## 🛠 Стек

**Django** · **Django REST Framework** · **Simple JWT** · **django-cors-headers** · **SQLite**

```
OpenJSON/
├── apps/
│   ├── user/        # пользователи, регистрация, права
│   └── post/        # посты и CRUD
├── OpenJSON/        # настройки и маршруты
├── mocdata.json     # 50 демо-постов
├── manage.py
└── requirements.txt
```

## 🤝 Участие в проекте

Идеи, баги и pull request'ы приветствуются, особенно от новичков!

1. Сделайте fork репозитория
2. Создайте ветку: `git checkout -b feature/my-idea`
3. Сделайте коммит: `git commit -m "Добавил мою идею"`
4. Отправьте ветку и откройте Pull Request

---

<div align="center">

**Пригодился проект? Поставьте ⭐ — это помогает другим новичкам его найти.**

</div>
