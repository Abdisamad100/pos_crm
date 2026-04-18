from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Supplier, StockMovement, PurchaseOrder
from pos.models import Product

@login_required
def supplier_list(request):
    suppliers = Supplier.objects.all()
    return render(request, 'inventory/supplier_list.html', {'suppliers': suppliers})

@login_required
def stock_movement_list(request):
    movements = StockMovement.objects.all().order_by('-created_at')
    return render(request, 'inventory/stock_movement_list.html', {'movements': movements})

@login_required
def add_stock(request):
    if request.method == 'POST':
        product_id = request.POST.get('product')
        quantity = int(request.POST.get('quantity'))
        reason = request.POST.get('reason')
        product = get_object_or_404(Product, id=product_id)
        
        StockMovement.objects.create(
            product=product,
            movement_type='IN',
            quantity=quantity,
            reason=reason
        )
        product.stock += quantity
        product.save()
        messages.success(request, f"Added {quantity} to {product.name}")
        return redirect('inventory:stock_movement_list')
    
    products = Product.objects.all()
    return render(request, 'inventory/add_stock.html', {'products': products})
