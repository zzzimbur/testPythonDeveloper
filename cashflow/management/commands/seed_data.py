"""
Команда для заполнения базы начальными данными.
Использование: python manage.py seed_data
"""
from django.core.management.base import BaseCommand
from cashflow.models import Status, TransactionType, Category, SubCategory, Transaction
from datetime import date
import random


class Command(BaseCommand):
    help = 'Заполняет базу данных начальными справочниками и демо-транзакциями'

    def handle(self, *args, **options):
        self.stdout.write('Создание справочников...')

        # Статусы
        statuses = {}
        for name in ['Бизнес', 'Личное', 'Налог']:
            obj, created = Status.objects.get_or_create(name=name)
            statuses[name] = obj
            if created:
                self.stdout.write(f'  Статус: {name}')

        # Типы
        t_income, _ = TransactionType.objects.get_or_create(name='Пополнение')
        t_expense, _ = TransactionType.objects.get_or_create(name='Списание')

        # Категории и подкатегории для Списания
        expense_cats = {
            'Инфраструктура': ['VPS', 'Proxy', 'Домен'],
            'Маркетинг':      ['Farpost', 'Avito', 'Яндекс.Директ'],
            'Зарплата':       ['Разработчики', 'Дизайнеры'],
            'Налоги':         ['НДС', 'Страховые взносы', 'УСН'],
        }
        # Категории и подкатегории для Пополнения
        income_cats = {
            'Клиенты':    ['Фриланс', 'Договор', 'Предоплата'],
            'Инвестиции': ['Дивиденды', 'Продажа активов'],
            'Прочее':     ['Возврат', 'Грант'],
        }

        cats = {}
        for cat_name, subcats in expense_cats.items():
            cat, _ = Category.objects.get_or_create(name=cat_name, transaction_type=t_expense)
            cats[cat_name] = cat
            for sub_name in subcats:
                SubCategory.objects.get_or_create(name=sub_name, category=cat)

        for cat_name, subcats in income_cats.items():
            cat, _ = Category.objects.get_or_create(name=cat_name, transaction_type=t_income)
            cats[cat_name] = cat
            for sub_name in subcats:
                SubCategory.objects.get_or_create(name=sub_name, category=cat)

        self.stdout.write('Создание демо-транзакций...')

        # Демо-транзакции
        demo = [
            # Пополнения
            (date(2026, 6, 1),  statuses['Бизнес'], t_income,  'Клиенты',    'Фриланс',             75000, 'Оплата за проект Telegram-бот'),
            (date(2026, 6, 5),  statuses['Бизнес'], t_income,  'Клиенты',    'Договор',             120000, 'Ежемесячный контракт'),
            (date(2026, 6, 10), statuses['Личное'], t_income,  'Прочее',     'Возврат',             5000,  'Возврат предоплаты'),
            # Списания
            (date(2026, 6, 2),  statuses['Бизнес'], t_expense, 'Инфраструктура', 'VPS',             2500,  'Сервер DigitalOcean'),
            (date(2026, 6, 3),  statuses['Бизнес'], t_expense, 'Маркетинг',  'Avito',               3000,  'Продвижение услуг'),
            (date(2026, 6, 7),  statuses['Налог'],  t_expense, 'Налоги',     'УСН',                 18000, 'Квартальный платёж'),
            (date(2026, 6, 12), statuses['Бизнес'], t_expense, 'Инфраструктура', 'Proxy',            800,  'Прокси-пул'),
            (date(2026, 6, 15), statuses['Личное'], t_expense, 'Зарплата',   'Разработчики',        50000, ''),
        ]

        for d, status, t_type, cat_name, sub_name, amount, comment in demo:
            cat = Category.objects.get(name=cat_name, transaction_type=t_type)
            sub = SubCategory.objects.get(name=sub_name, category=cat)
            Transaction.objects.get_or_create(
                date=d, status=status, transaction_type=t_type,
                category=cat, subcategory=sub, amount=amount,
                defaults={'comment': comment},
            )

        self.stdout.write(self.style.SUCCESS('✓ База заполнена начальными данными'))
