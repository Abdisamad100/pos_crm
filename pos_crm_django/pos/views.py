import json
from decimal import Decimal
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.db import transaction
from django.contrib import messages
from .models import Product, Sale, SaleItem
from customers.models import Customer
from core_settings.models import BusinessSetting



from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import ProductForm

def product_create(request):
    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Product created successfully")
            return redirect('pos:product_list')  # change if needed
    else:
        form = ProductForm()

    return render(request, 'pos/product_form.html', {'form': form})

@login_required
def product_list(request):
    products = Product.objects.all()
    return render(request, 'pos/product_list.html', {'products': products})

@login_required
def product_search(request):
    query = request.GET.get('q', '')
    products = Product.objects.filter(active=True)
    if query:
        products = products.filter(name__icontains=query) | products.filter(sku__icontains=query) | products.filter(barcode=query)
    
    data = []
    for p in products[:10]:
        data.append({
            'id': p.id,
            'name': p.name,
            'price': str(p.price),
            'stock': p.stock,
            'sku': p.sku
        })
    return JsonResponse(data, safe=False)

@login_required
def create_sale(request):
    customers = Customer.objects.all()
    settings = BusinessSetting.objects.first()
    tax_rate = settings.tax_rate if settings else Decimal('0.00')
    return render(request, 'pos/sale_form_ajax.html', {
        'customers': customers,
        'tax_rate': tax_rate
    })

@login_required
@transaction.atomic
def process_sale(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            customer_id = data.get('customer_id')
            items = data.get('items', [])
            payment_method = data.get('payment_method', 'CASH')
            discount = Decimal(data.get('discount', '0.00'))
            tax = Decimal(data.get('tax', '0.00'))
            
            customer = Customer.objects.get(id=customer_id) if customer_id else None
            
            sale = Sale.objects.create(
                customer=customer,
                payment_method=payment_method,
                discount=discount,
                tax=tax
            )
            
            for item in items:
                product = Product.objects.get(id=item['id'])
                qty = int(item['quantity'])
                
                if product.stock < qty:
                    raise Exception(f"Insufficient stock for {product.name}")
                
                line_total = product.price * qty
                SaleItem.objects.create(
                    sale=sale,
                    product=product,
                    quantity=qty,
                    unit_price=product.price,
                    line_total=line_total
                )
                
                product.stock -= qty
                product.save()
            
            sale.recalculate_totals()
            
            if customer:
                customer.loyalty_points += int(sale.total // 10)
                customer.save()
                
            return JsonResponse({'success': True, 'sale_id': sale.id})
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})
    return JsonResponse({'success': False, 'error': 'Invalid request'})

@login_required
def sales_list(request):
    sales = Sale.objects.all().order_by('-created_at')
    return render(request, 'pos/sales_list.html', {'sales': sales})

@login_required
def sale_detail(request, pk):
    sale = get_object_or_404(Sale, pk=pk)
    return render(request, 'pos/sale_detail.html', {'sale': sale})

@login_required
@transaction.atomic
def refund_sale(request, pk):
    sale = get_object_or_404(Sale, pk=pk)
    if sale.status == 'REFUNDED':
        messages.error(request, "This sale has already been refunded.")
        return redirect('pos:sale_detail', pk=pk)
    
    # Return stock
    for item in sale.items.all():
        if item.product:
            item.product.stock += item.quantity
            item.product.save()
            
    sale.status = 'REFUNDED'
    sale.save()
    messages.success(request, f"Sale #{sale.id} has been refunded and stock returned.")
    return redirect('pos:sale_detail', pk=pk)
