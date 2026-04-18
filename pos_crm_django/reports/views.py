import csv
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from pos.models import Sale, Product
from django.db.models import Sum

@login_required
def sales_report(request):
    sales_by_day = Sale.objects.values('created_at__date').annotate(total=Sum('total')).order_by('-created_at__date')
    top_products = Product.objects.annotate(total_sold=Sum('saleitem__quantity')).order_by('-total_sold')[:10]
    
    return render(request, 'reports/sales_report.html', {
        'sales_by_day': sales_by_day,
        'top_products': top_products
    })

@login_required
def export_sales_csv(request):
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="sales_report.csv"'
    
    writer = csv.writer(response)
    writer.writerow(['ID', 'Customer', 'Date', 'Total', 'Status', 'Payment Method'])
    
    sales = Sale.objects.all().order_by('-created_at')
    for sale in sales:
        writer.writerow([
            sale.id,
            sale.customer.name if sale.customer else 'Walk-in',
            sale.created_at.strftime('%Y-%m-%d %H:%M'),
            sale.total,
            sale.status,
            sale.payment_method
        ])
        
    return response
