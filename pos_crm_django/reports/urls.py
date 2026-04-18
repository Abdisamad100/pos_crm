from django.urls import path
from . import views

app_name = 'reports'

urlpatterns = [
    path('sales/', views.sales_report, name='sales_report'),
    path('sales/export/csv/', views.export_sales_csv, name='export_sales_csv'),
]
