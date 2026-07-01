# ДДС — Веб-сервис учёта движения денежных средств

Веб-приложение на Django + Django REST Framework для создания, просмотра, редактирования и удаления записей о движении денежных средств.

## Технологии

- **Backend:** Python 3.10+, Django 4.2.30, Django REST Framework 3.15
- **База данных:** SQLite
- **Frontend:** Bootstrap 5, Vanilla JS (работает с REST API)
- **Фильтрация:** django-filter

## Возможности

- Создание, редактирование, удаление транзакций
- Фильтрация по дате (период), статусу, типу, категории, подкатегории
- Каскадные зависимости: тип → категория → подкатегория
- Серверная и клиентская валидация логических зависимостей
- Управление справочниками (статусы, типы, категории, подкатегории)
- Итоговая строка с доходами, расходами и балансом
- Django Admin для всех сущностей

---

## Быстрый старт

### 1. Клонировать репозиторий

```bash
git clone https://github.com/<your-username>/dds-project.git
cd dds-project
```

### 2. Создать виртуальное окружение и установить зависимости

```bash
python -m venv venv
source venv/bin/activate        # Linux/macOS
# venv\Scripts\activate.bat     # Windows

pip install -r requirements.txt
```

### 3. Настроить базу данных

```bash
python manage.py migrate
```

### 4. Заполнить начальными данными (справочники + демо-транзакции)

```bash
python manage.py seed_data
```

### 5. Запустить сервер

```bash
python manage.py runserver
```

Приложение доступно по адресу: **http://127.0.0.1:8000/**

---

## Структура проекта

```
dds_project/
├── config/                 # Настройки Django
│   ├── settings.py
│   └── urls.py
└── cashflow/               # Основное приложение
    ├── models.py           # Модели: Status, TransactionType, Category, SubCategory, Transaction
    ├── serializers.py      # DRF-сериализаторы с валидацией зависимостей
    ├── views.py            # ViewSets (API) + TemplateView (HTML-страницы)
    ├── filters.py          # TransactionFilter (django-filter)
    ├── urls.py             # URL-маршруты: страницы + /api/...
    ├── admin.py            # Django Admin
    ├── management/
    │   └── commands/
    │       └── seed_data.py   # Команда начального заполнения
    └── templates/cashflow/
        ├── base.html
        ├── index.html          # Главная: список + фильтры
        ├── transaction_form.html  # Создание/редактирование
        └── references.html     # Управление справочниками
```

## API эндпоинты

| Метод | URL | Описание |
|-------|-----|----------|
| GET/POST | `/api/transactions/` | Список и создание транзакций |
| GET/PUT/DELETE | `/api/transactions/{id}/` | Получение, обновление, удаление |
| GET/POST | `/api/statuses/` | Управление статусами |
| GET/POST | `/api/types/` | Управление типами |
| GET/POST | `/api/categories/?transaction_type={id}` | Категории (с фильтром по типу) |
| GET/POST | `/api/subcategories/?category={id}` | Подкатегории (с фильтром по категории) |

Параметры фильтрации транзакций: `date_from`, `date_to`, `status`, `transaction_type`, `category`, `subcategory`

## Django Admin

Создать суперпользователя:
```bash
python manage.py createsuperuser
```
Перейти на: http://127.0.0.1:8000/admin/

## Замечания

> Приложение работает в режиме DEBUG с отключённой аутентификацией API — для production-окружения необходимо настроить AUTH, CSRF-защиту и задать SECRET_KEY через переменные окружения.
