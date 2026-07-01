from django.db import models
from django.utils import timezone


class Status(models.Model):
    """Статус записи ДДС: Бизнес, Личное, Налог и т.д."""
    name = models.CharField(max_length=100, unique=True, verbose_name='Название')

    class Meta:
        verbose_name = 'Статус'
        verbose_name_plural = 'Статусы'
        ordering = ['name']

    def __str__(self):
        return self.name


class TransactionType(models.Model):
    """Тип транзакции: Пополнение, Списание и т.д."""
    name = models.CharField(max_length=100, unique=True, verbose_name='Название')

    class Meta:
        verbose_name = 'Тип'
        verbose_name_plural = 'Типы'
        ordering = ['name']

    def __str__(self):
        return self.name


class Category(models.Model):
    """Категория расходов/доходов, привязанная к типу транзакции."""
    name = models.CharField(max_length=100, verbose_name='Название')
    transaction_type = models.ForeignKey(
        TransactionType,
        on_delete=models.CASCADE,
        related_name='categories',
        verbose_name='Тип',
    )

    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'
        unique_together = ['name', 'transaction_type']
        ordering = ['transaction_type__name', 'name']

    def __str__(self):
        return f'{self.name} [{self.transaction_type}]'


class SubCategory(models.Model):
    """Подкатегория, привязанная к категории."""
    name = models.CharField(max_length=100, verbose_name='Название')
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name='subcategories',
        verbose_name='Категория',
    )

    class Meta:
        verbose_name = 'Подкатегория'
        verbose_name_plural = 'Подкатегории'
        unique_together = ['name', 'category']
        ordering = ['category__name', 'name']

    def __str__(self):
        return f'{self.name} → {self.category.name}'


class Transaction(models.Model):
    """Запись о движении денежных средств."""
    date = models.DateField(default=timezone.now, verbose_name='Дата')
    status = models.ForeignKey(
        Status, on_delete=models.PROTECT, verbose_name='Статус'
    )
    transaction_type = models.ForeignKey(
        TransactionType, on_delete=models.PROTECT, verbose_name='Тип'
    )
    category = models.ForeignKey(
        Category, on_delete=models.PROTECT, verbose_name='Категория'
    )
    subcategory = models.ForeignKey(
        SubCategory, on_delete=models.PROTECT, verbose_name='Подкатегория'
    )
    amount = models.DecimalField(
        max_digits=12, decimal_places=2, verbose_name='Сумма (₽)'
    )
    comment = models.TextField(blank=True, default='', verbose_name='Комментарий')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Создано')

    class Meta:
        verbose_name = 'Транзакция'
        verbose_name_plural = 'Транзакции'
        ordering = ['-date', '-created_at']

    def __str__(self):
        return f'{self.date} | {self.transaction_type} | {self.amount} ₽'
