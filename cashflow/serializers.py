from rest_framework import serializers
from .models import Status, TransactionType, Category, SubCategory, Transaction


class StatusSerializer(serializers.ModelSerializer):
    class Meta:
        model = Status
        fields = ['id', 'name']


class TransactionTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = TransactionType
        fields = ['id', 'name']


class CategorySerializer(serializers.ModelSerializer):
    transaction_type_name = serializers.CharField(
        source='transaction_type.name', read_only=True
    )

    class Meta:
        model = Category
        fields = ['id', 'name', 'transaction_type', 'transaction_type_name']


class SubCategorySerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.name', read_only=True)
    transaction_type_id = serializers.IntegerField(
        source='category.transaction_type_id', read_only=True
    )

    class Meta:
        model = SubCategory
        fields = ['id', 'name', 'category', 'category_name', 'transaction_type_id']


class TransactionSerializer(serializers.ModelSerializer):
    # Поля только для чтения — для отображения в таблице
    status_name = serializers.CharField(source='status.name', read_only=True)
    transaction_type_name = serializers.CharField(
        source='transaction_type.name', read_only=True
    )
    category_name = serializers.CharField(source='category.name', read_only=True)
    subcategory_name = serializers.CharField(
        source='subcategory.name', read_only=True
    )

    class Meta:
        model = Transaction
        fields = [
            'id', 'date',
            'status', 'status_name',
            'transaction_type', 'transaction_type_name',
            'category', 'category_name',
            'subcategory', 'subcategory_name',
            'amount', 'comment', 'created_at',
        ]

    def validate(self, data):
        """Проверка логических зависимостей между полями."""
        # При PATCH берём текущие значения, если поля не переданы
        instance = self.instance
        t_type = data.get('transaction_type', instance.transaction_type if instance else None)
        category = data.get('category', instance.category if instance else None)
        subcategory = data.get('subcategory', instance.subcategory if instance else None)

        if category and t_type:
            if category.transaction_type_id != t_type.id:
                raise serializers.ValidationError({
                    'category': (
                        f'Категория «{category.name}» не относится '
                        f'к типу «{t_type.name}».'
                    )
                })

        if subcategory and category:
            if subcategory.category_id != category.id:
                raise serializers.ValidationError({
                    'subcategory': (
                        f'Подкатегория «{subcategory.name}» не относится '
                        f'к категории «{category.name}».'
                    )
                })

        return data
