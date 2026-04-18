from decimal import Decimal
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.db.models import Sum
from customers.models import Customer
from pos.models import Product, Sale

@login_required
def dashboard(request):
    recent_sales = Sale.objects.select_related('customer').order_by('-created_at')[:5]
    total_revenue = Sale.objects.filter(status='COMPLETED').aggregate(total=Sum('total'))['total'] or Decimal('0.00')
    
    context = {
        'customer_count': Customer.objects.count(),
        'product_count': Product.objects.count(),
        'sales_count': Sale.objects.count(),
        'total_revenue': total_revenue,
        'recent_sales': recent_sales,
    }
    return render(request, 'core/dashboard.html', context)
