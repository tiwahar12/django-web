from django.db import models

# Create your models here.
class list(models.Model):
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField()
    image = models.CharField(max_length=2083)

    def __str__(self):
        return self.name
