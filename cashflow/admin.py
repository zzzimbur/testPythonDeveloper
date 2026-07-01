from django.contrib import admin
from .models import Status, TransactionType, Category, SubCategory, Transaction


@admin.register(Status)
class StatusAdmin(admin.ModelAdmin):
    list_display = ['id', 'name']


@admin.register(TransactionType)
class TransactionTypeAdmin(admin.ModelAdmin):
    list_display = ['id', 'name']


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'transaction_type']
    list_filter = ['transaction_type']


@admin.register(SubCategory)
class SubCategoryAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'category']
    list_filter = ['category__transaction_type', 'category']


@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ['date', 'status', 'transaction_type', 'category', 'subcategory', 'amount', 'comment']
    list_filter = ['status', 'transaction_type', 'category']
    date_hierarchy = 'date'
