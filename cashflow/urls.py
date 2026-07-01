from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register('statuses', views.StatusViewSet, basename='status')
router.register('types', views.TransactionTypeViewSet, basename='type')
router.register('categories', views.CategoryViewSet, basename='category')
router.register('subcategories', views.SubCategoryViewSet, basename='subcategory')
router.register('transactions', views.TransactionViewSet, basename='transaction')

urlpatterns = [
    # Страницы
    path('', views.IndexView.as_view(), name='index'),
    path('transactions/create/', views.TransactionFormView.as_view(), name='transaction-create'),
    path('transactions/<int:pk>/edit/', views.TransactionFormView.as_view(), name='transaction-edit'),
    path('references/', views.ReferencesView.as_view(), name='references'),

    # REST API
    path('api/', include(router.urls)),
]
