from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import BusinessSetting

@login_required
def settings_view(request):
    settings = BusinessSetting.objects.first()
    if not settings:
        settings = BusinessSetting.objects.create()
        
    if request.method == 'POST':
        settings.business_name = request.POST.get('business_name')
        settings.email = request.POST.get('email')
        settings.phone = request.POST.get('phone')
        settings.address = request.POST.get('address')
        settings.currency_symbol = request.POST.get('currency_symbol')
        settings.tax_rate = request.POST.get('tax_rate')
        settings.receipt_footer = request.POST.get('receipt_footer')
        settings.save()
        messages.success(request, "Settings updated successfully.")
        return redirect('core_settings:settings_view')
        
    return render(request, 'core_settings/settings_form.html', {'settings': settings})
