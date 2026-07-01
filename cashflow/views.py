from django.views.generic import TemplateView
from rest_framework import viewsets, filters
from django_filters.rest_framework import DjangoFilterBackend

from .models import Status, TransactionType, Category, SubCategory, Transaction
from .serializers import (
    StatusSerializer, TransactionTypeSerializer,
    CategorySerializer, SubCategorySerializer, TransactionSerializer,
)
from .filters import TransactionFilter


# ── HTML-страницы ────────────────────────────────────────────────────────────

class IndexView(TemplateView):
    """Главная страница — список транзакций с фильтрами."""
    template_name = 'cashflow/index.html'


class TransactionFormView(TemplateView):
    """Страница создания / редактирования транзакции."""
    template_name = 'cashflow/transaction_form.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        # pk есть только при редактировании
        ctx['transaction_id'] = kwargs.get('pk', 'null')
        return ctx


class ReferencesView(TemplateView):
    """Страница управления справочниками (статусы, типы, категории, подкатегории)."""
    template_name = 'cashflow/references.html'


# ── DRF ViewSets (REST API) ──────────────────────────────────────────────────

class StatusViewSet(viewsets.ModelViewSet):
    queryset = Status.objects.all()
    serializer_class = StatusSerializer


class TransactionTypeViewSet(viewsets.ModelViewSet):
    queryset = TransactionType.objects.all()
    serializer_class = TransactionTypeSerializer


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.select_related('transaction_type').all()
    serializer_class = CategorySerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['transaction_type']


class SubCategoryViewSet(viewsets.ModelViewSet):
    queryset = SubCategory.objects.select_related('category__transaction_type').all()
    serializer_class = SubCategorySerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['category']


class TransactionViewSet(viewsets.ModelViewSet):
    queryset = Transaction.objects.select_related(
        'status', 'transaction_type', 'category', 'subcategory'
    ).all()
    serializer_class = TransactionSerializer
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_class = TransactionFilter
    ordering_fields = ['date', 'amount', 'created_at']
    ordering = ['-date', '-created_at']
