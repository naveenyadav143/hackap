from django.db import models
from django.contrib.auth.models import AbstractUser

# Custom User model
class User(AbstractUser):
    phone = models.CharField(max_length=15, unique=True, null=True, blank=True)
    household = models.ForeignKey('Household', on_delete=models.SET_NULL, null=True, blank=True)
    role = models.CharField(
        max_length=20,
        choices=[('Owner','Owner'), ('Member','Member')],
        default='Member'
    )

    class Meta:
        verbose_name = 'User'
        verbose_name_plural = 'Users'

# Household model
class Household(models.Model):
    name = models.CharField(max_length=200, null=False, blank=False)

    def __str__(self):
        return self.name
# AccountEntry model
class AccountEntry(models.Model):
    household = models.ForeignKey(Household, on_delete=models.CASCADE)
    type = models.CharField(max_length=10, choices=[('income','Income'), ('expense','Expense')])
    category = models.CharField(max_length=50)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    date = models.DateField()
    created_by = models.ForeignKey('User', on_delete=models.SET_NULL, null=True)
    synced = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.type} - {self.amount} - {self.category}"
