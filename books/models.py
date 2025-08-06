
from django.db import models

class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=6, decimal_places=2)
    discount = models.DecimalField(max_digits=4, decimal_places=2, default=0.0)
    description = models.TextField()

    def get_discounted_price(self):
        return self.price - (self.price * self.discount / 100)

    def __str__(self):
        return self.title
