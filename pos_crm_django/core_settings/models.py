from django.db import models

class BusinessSetting(models.Model):
    business_name = models.CharField(max_length=255, default='My Business')
    address = models.TextField(blank=True)
    phone = models.CharField(max_length=50, blank=True)
    email = models.EmailField(blank=True)
    currency_symbol = models.CharField(max_length=10, default='$')
    tax_rate = models.DecimalField(max_digits=5, decimal_places=2, default=0.00)
    receipt_footer = models.TextField(blank=True, default='Thank you for your business!')

    def __str__(self):
        return self.business_name

    class Meta:
        verbose_name = "Business Setting"
        verbose_name_plural = "Business Settings"
