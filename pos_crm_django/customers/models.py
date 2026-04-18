from django.db import models

class Customer(models.Model):
    TAG_CHOICES = [
        ('NEW', 'New'),
        ('VIP', 'VIP'),
        ('RETURNING', 'Returning'),
        ('INACTIVE', 'Inactive'),
    ]
    name = models.CharField(max_length=200)
    email = models.EmailField(unique=True, blank=True, null=True)
    phone = models.CharField(max_length=20, blank=True)
    address = models.TextField(blank=True)
    loyalty_points = models.IntegerField(default=0)
    tag = models.CharField(max_length=20, choices=TAG_CHOICES, default='NEW')
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class InteractionLog(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='logs')
    note = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Log for {self.customer.name} at {self.created_at}"
