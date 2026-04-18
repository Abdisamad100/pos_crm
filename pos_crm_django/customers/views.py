from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Customer, InteractionLog
from pos.models import Sale

@login_required
def customer_list(request):
    query = request.GET.get('q', '')
    tag = request.GET.get('tag', '')
    customers = Customer.objects.all()
    
    if query:
        customers = customers.filter(name__icontains=query) | customers.filter(email__icontains=query)
    if tag:
        customers = customers.filter(tag=tag)
        
    return render(request, 'customers/customer_list.html', {
        'customers': customers,
        'tag_choices': Customer.TAG_CHOICES
    })

@login_required
def customer_detail(request, pk):
    customer = get_object_or_404(Customer, pk=pk)
    sales = Sale.objects.filter(customer=customer).order_by('-created_at')
    logs = customer.logs.all().order_by('-created_at')
    
    if request.method == 'POST':
        note = request.POST.get('note')
        if note:
            InteractionLog.objects.create(customer=customer, note=note)
            messages.success(request, "Interaction log added.")
            return redirect('customers:customer_detail', pk=pk)
            
    return render(request, 'customers/customer_detail.html', {
        'customer': customer,
        'sales': sales,
        'logs': logs
    })

@login_required
def customer_create(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        tag = request.POST.get('tag', 'NEW')
        
        Customer.objects.create(name=name, email=email, phone=phone, tag=tag)
        messages.success(request, "Customer created successfully.")
        return redirect('customers:customer_list')
        
    return render(request, 'customers/customer_form.html', {
        'tag_choices': Customer.TAG_CHOICES
    })
