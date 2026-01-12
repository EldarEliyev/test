from django.db import models

class Book(models.Model):
    title = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    has_stock = models.BooleanField(default=False)
    author = models.CharField(max_length=40)

    def __str__(self):
        return self.title
    
    