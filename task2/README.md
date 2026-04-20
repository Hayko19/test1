# Product Store API

REST API магазина продуктов, реализованный на Django REST Framework.

## Функционал
- **Каталог товаров:** CRUD категорий, подкатегорий и продуктов через админ-панель.
- **Публичное API:** Просмотр списка категорий с подкатегориями и списка продуктов с привязкой к категориям (с пагинацией).
- **Корзина:** Добавление, изменение количества, удаление товаров, подсчет итоговой суммы и количества.
- **Авторизация:** Token-based аутентификация для работы с корзиной.
- **Изображения:** Загрузка и вывод изображений продуктов в 3-х размерах.
- **Документация:** Swagger UI.

## Технологии
- Python 3.9+
- Django 4.2+
- Django REST Framework
- DRF-YASG (Swagger)
- SQLite (для локальной разработки)

## Запуск приложения локально

### Быстрый старт (одной командой)

```bash
# Перейдите в папку task2/
cd task2

# Установите зависимости
pip install -r requirements.txt

# Миграции + загрузка фикстур + создание суперпользователя
python manage.py migrate
python manage.py loaddata fixtures/initial_data.json
python manage.py createsuperuser  # Создайте собственный аккаунт

# Запуск сервера
python manage.py runserver
```

### Пошаговая установка

1. Клонируйте репозиторий и перейдите в папку проекта.
2. Создайте и активируйте виртуальное окружение:
   ```bash
   python -m venv venv
   source venv/bin/activate  # Linux/Mac
   # или
   venv\Scripts\activate     # Windows
   ```

3. Установите зависимости:
   ```bash
   pip install -r requirements.txt
   ```

4. Выполните миграции БД:
   ```bash
   python manage.py migrate
   ```

5. Загрузите тестовые данные (фикстуры):
   ```bash
   python manage.py loaddata fixtures/initial_data.json
   ```
   > В фикстурах содержится суперпользователь `admin` (email: `admin@example.com`). Если вы хотите создать свой аккаунт, используйте:
   ```bash
   python manage.py createsuperuser
   ```

6. Запустите сервер разработки:
   ```bash
   python manage.py runserver
   ```

Сервер будет доступен по адресу **http://127.0.0.1:8000**.

## Эндпоинты API

| Метод | Endpoint | Описание | Доступ |
|-------|----------|---------|--------|
| GET | `/api/categories/` | Список категорий с подкатегориями | Любой |
| GET | `/api/products/` | Список продуктов | Любой |
| POST | `/api/auth/token/` | Получить токен авторизации | Любой |
| GET | `/api/cart/` | Просмотр корзины | По токену |
| POST | `/api/cart/add/` | Добавить товар в корзину | По токену |
| PATCH | `/api/cart/items/<id>/` | Изменить количество товара | По токену |
| DELETE | `/api/cart/items/<id>/` | Удалить товар из корзины | По токену |
| DELETE | `/api/cart/` | Очистить корзину полностью | По токену |

### Примеры запросов с curl

#### 1. Получить список категорий
```bash
curl -X GET http://127.0.0.1:8000/api/categories/
```

Ответ:
```json
{
  "count": 1,
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 1,
      "name": "Электроника",
      "slug": "electronics",
      "image": null,
      "subcategories": [
        {
          "id": 1,
          "name": "Смартфоны",
          "slug": "smartphones",
          "image": null
        }
      ]
    }
  ]
}
```

#### 2. Получить список продуктов
```bash
curl -X GET http://127.0.0.1:8000/api/products/
```

#### 3. Получить токен авторизации
```bash
curl -X POST http://127.0.0.1:8000/api/auth/token/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "admin",
    "password": "your_password"
  }'
```

Ответ:
```json
{
  "token": "abc123def456..."
}
```

#### 4. Просмотр корзины (требует токен)
```bash
curl -X GET http://127.0.0.1:8000/api/cart/ \
  -H "Authorization: Token YOUR_TOKEN_HERE"
```

#### 5. Добавить товар в корзину
```bash
curl -X POST http://127.0.0.1:8000/api/cart/add/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Token YOUR_TOKEN_HERE" \
  -d '{
    "product_id": 1,
    "quantity": 2
  }'
```

#### 6. Изменить количество товара в корзине
```bash
curl -X PATCH http://127.0.0.1:8000/api/cart/items/1/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Token YOUR_TOKEN_HERE" \
  -d '{
    "quantity": 5
  }'
```

#### 7. Удалить товар из корзины
```bash
curl -X DELETE http://127.0.0.1:8000/api/cart/items/1/ \
  -H "Authorization: Token YOUR_TOKEN_HERE"
```

#### 8. Очистить корзину полностью
```bash
curl -X DELETE http://127.0.0.1:8000/api/cart/ \
  -H "Authorization: Token YOUR_TOKEN_HERE"
```

### Интерактивная документация (Swagger UI)

Документация Swagger доступна по адресу **http://127.0.0.1:8000/swagger/**

Здесь вы можете:
- Просмотреть все доступные endpoints
- Посмотреть структуру запросов и ответов
- Тестировать endpoints прямо в браузере (нужно ввести токен в поле авторизации)

Альтернативная документация: **http://127.0.0.1:8000/redoc/**

## Автотесты

Проект покрыт автотестами для основных endpoints (GET и POST методы).

### Запуск всех тестов:
```bash
python manage.py test catalog cart
```

### Запуск тестов для конкретного приложения:
```bash
# Тесты каталога (категории, продукты, авторизация)
python manage.py test catalog

# Тесты корзины
python manage.py test cart
```

### Запуск конкретного теста:
```bash
# GET тест категорий
python manage.py test catalog.tests.CategoryListGETTest

# POST тест авторизации
python manage.py test catalog.tests.TokenAuthPOSTTest

# POST тест добавления в корзину
python manage.py test cart.tests.CartAddPOSTTest

# GET тест просмотра корзины
python manage.py test cart.tests.CartGETTest
```

### Покрытие тестами

- **GET /api/categories/** — `CategoryListGETTest` (проверяет пагинацию, наличие подкатегорий)
- **POST /api/auth/token/** — `TokenAuthPOSTTest` (проверяет получение токена и авторизацию)
- **GET /api/cart/** — `CartGETTest` (проверяет просмотр корзины, доступ по токену)
- **POST /api/cart/add/** — `CartAddPOSTTest` (проверяет добавление товаров, накопление количества)

Все тесты используют фикстуры для создания тестовых данных и проверяют как успешные, так и ошибочные сценарии.
