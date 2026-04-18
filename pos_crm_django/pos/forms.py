from django import forms

from customers.models import Customer

from .models import Product, Sale


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'sku', 'price', 'stock', 'active']


class SaleForm(forms.ModelForm):
    customer = forms.ModelChoiceField(
        queryset=Customer.objects.all(),
        required=False,
        empty_label='Walk-in Customer',
    )

    class Meta:
        model = Sale
        fields = ['customer', 'payment_method', 'discount', 'tax']
