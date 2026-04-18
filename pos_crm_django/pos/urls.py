from django.urls import path
from . import views

app_name = 'pos'

urlpatterns = [
    path('products/create/', views.product_create, name='product_create'),
    path('products/', views.product_list, name='product_list'),
    path('products/search/', views.product_search, name='product_search'),
    path('sales/', views.sales_list, name='sales_list'),
    path('sales/new/', views.create_sale, name='create_sale'),
    path('sales/process/', views.process_sale, name='process_sale'),
    path('sales/<int:pk>/', views.sale_detail, name='sale_detail'),
    path('sales/<int:pk>/refund/', views.refund_sale, name='refund_sale'),
]
