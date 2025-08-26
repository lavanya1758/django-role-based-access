from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    ROLE_CHOICES = (
        ('Admin', 'Admin'),
        ('Manager', 'Manager'),
        ('Cashier', 'Cashier'),
        ('Waiter', 'Waiter'),
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='Waiter')

    def __str__(self):
        return f"{self.username} ({self.role})"


class Menu(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Order(models.Model):
    item = models.ForeignKey("core.Menu", on_delete=models.CASCADE)   # string reference
    created_by = models.ForeignKey("core.User", on_delete=models.CASCADE)

    def __str__(self):
        return f"Order of {self.item} by {self.created_by.username}"


class Payment(models.Model):
    order = models.ForeignKey("core.Order", on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=8, decimal_places=2)

    def __str__(self):
        return f"Payment for {self.order} - {self.amount}"
