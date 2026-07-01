import django_filters
from .models import Transaction


class TransactionFilter(django_filters.FilterSet):
    """Фильтр для списка транзакций."""
    date_from = django_filters.DateFilter(field_name='date', lookup_expr='gte')
    date_to = django_filters.DateFilter(field_name='date', lookup_expr='lte')

    class Meta:
        model = Transaction
        fields = [
            'status',
            'transaction_type',
            'category',
            'subcategory',
            'date_from',
            'date_to',
        ]
