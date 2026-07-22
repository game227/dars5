from django.db import models
from django.utils.text import slugify
from django.contrib.auth.models import AbstractUser

class Smart(AbstractUser):
    brand = models.CharField(max_length=100)
    model = models.CharField(max_length=100)
    ram = models.PositiveIntegerField()
    storage = models.PositiveIntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    in_stock = models.BooleanField(default=True)
    slug = models.SlugField(unique=True, blank=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(f"{self.brand}-{self.model}")
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.brand} {self.model}"