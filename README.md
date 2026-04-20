# Тестовое задание

Этот репозиторий содержит решение тестового задания для отдела бэкенд на Django, состоящего из двух частей:

1. **[Задача 1](task1/)** — Программа генерации последовательности 122333444455555...
2. **[Задача 2](task2/)** — REST API магазина продуктов на Django REST Framework

---

## 📋 Задача 1: Последовательность

**Описание:** Программа, которая выводит n первых элементов последовательности, где каждое число повторяется столько раз, сколько оно равно.

**Пример:** 
```
1 2 2 3 3 3 4 4 4 4 5 5 5 5 5 ...
```

**Файл:** [task1/1.py](task1/1.py)

**Запуск:**
```bash
cd task1
python 1.py
```

---

## 🛍️ Задача 2: REST API Магазина

**Описание:** Полнофункциональное REST API для интернет-магазина на Django REST Framework с каталогом товаров, категориями, подкатегориями и системой корзины.

### Основной функционал:

- ✅ **Каталог товаров:** CRUD операции с категориями, подкатегориями и продуктами через админ-панель
- ✅ **Публичные endpoints:** Просмотр категорий и продуктов (с пагинацией)
- ✅ **Корзина:** Добавление, изменение количества, удаление товаров, подсчет итогов
- ✅ **Авторизация:** Token-based аутентификация для операций с корзиной
- ✅ **Изображения:** Поддержка изображений продуктов в 3-х размерах (small, medium, large)
- ✅ **Документация:** Интерактивная документация Swagger/OpenAPI
- ✅ **Автотесты:** Покрытие основных GET и POST endpoints
- ✅ **Фикстуры:** Загружаемые тестовые данные

### Быстрый старт:

```bash
cd task2

# Установка зависимостей
pip install -r requirements.txt

# Подготовка БД и данных
python manage.py migrate
python manage.py loaddata fixtures/initial_data.json
python manage.py createsuperuser  # (опционально, если хотите свой аккаунт)

# Запуск сервера
python manage.py runserver
```

### Доступные endpoints:

| Метод | Endpoint | Описание |
|-------|----------|---------|
| GET | `/api/categories/` | Список категорий с подкатегориями |
| GET | `/api/products/` | Список продуктов |
| POST | `/api/auth/token/` | Получить токен авторизации |
| GET | `/api/cart/` | Просмотр корзины |
| POST | `/api/cart/add/` | Добавить товар в корзину |
| PATCH | `/api/cart/items/<id>/` | Изменить количество товара |
| DELETE | `/api/cart/items/<id>/` | Удалить товар из корзины |
| DELETE | `/api/cart/` | Очистить корзину |

### Документация:

- **Swagger UI:** http://127.0.0.1:8000/swagger/
- **ReDoc:** http://127.0.0.1:8000/redoc/
- **Полная документация:** [task2/README.md](task2/README.md)

### Запуск тестов:

```bash
cd task2
python manage.py test catalog cart
```

---

## 📁 Структура репозитория

```
testsarafan/
├── task1/                      # Задача 1: Последовательность
│   └── 1.py                   # Основной файл с решением
├── task2/                      # Задача 2: Django REST API
│   ├── manage.py
│   ├── requirements.txt        # Python зависимости
│   ├── README.md              # Подробная документация
│   ├── db.sqlite3             # БД (в .gitignore)
│   ├── store/                 # Основное приложение Django
│   │   ├── settings.py        # Конфигурация проекта
│   │   ├── urls.py            # Главные URL routes
│   │   └── ...
│   ├── catalog/               # Приложение каталога (категории, продукты)
│   │   ├── models.py          # Модели Category, Subcategory, Product
│   │   ├── serializers.py     # DRF сериализаторы
│   │   ├── views.py           # APIViews для категорий и продуктов
│   │   ├── urls.py            # URL routes для каталога
│   │   ├── tests.py           # GET и POST тесты
│   │   └── migrations/
│   ├── cart/                  # Приложение корзины
│   │   ├── models.py          # Модели Cart и CartItem
│   │   ├── serializers.py     # Сериализаторы корзины
│   │   ├── views.py           # Views для управления корзиной
│   │   ├── urls.py            # URL routes для корзины
│   │   ├── tests.py           # GET и POST тесты
│   │   └── migrations/
│   ├── fixtures/              # Тестовые данные
│   │   └── initial_data.json  # Фикстуры (admin user, категории, продукты)
│   └── media/                 # Загруженные медиа-файлы
│
├── .gitignore                 # Исключения для git
└── README.md                  # Этот файл
```

---

## 🛠️ Требования

### Python версия
- Python 3.9+

### Для задачи 1
- Только стандартная библиотека Python (без зависимостей)

### Для задачи 2
- Django 4.2+
- Django REST Framework
- DRF-YASG (Swagger документация)
- Pillow (обработка изображений)
- sqlite3 (встроена в Python)

Все зависимости указаны в [task2/requirements.txt](task2/requirements.txt)

---

## 📖 Дополнительная информация

### Авторизация в API

1. **Получите токен:**
   ```bash
   curl -X POST http://127.0.0.1:8000/api/auth/token/ \
     -H "Content-Type: application/json" \
     -d '{"username": "admin", "password": "your_password"}'
   ```

2. **Используйте токен в запросах:**
   ```bash
   curl -X GET http://127.0.0.1:8000/api/cart/ \
     -H "Authorization: Token YOUR_TOKEN_HERE"
   ```

### Администраторская панель

Доступна по адресу: **http://127.0.0.1:8000/admin/**

Для входа используйте учетные данные суперпользователя (созданные через `createsuperuser` или из фикстур: `admin`).
