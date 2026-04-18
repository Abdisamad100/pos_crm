from django.urls import path
from . import views

app_name = 'inventory'

urlpatterns = [
    path('suppliers/', views.supplier_list, name='supplier_list'),
    path('movements/', views.stock_movement_list, name='stock_movement_list'),
    path('add-stock/', views.add_stock, name='add_stock'),
]
