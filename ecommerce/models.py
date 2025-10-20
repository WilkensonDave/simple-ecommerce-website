from django.db import models
from django.utils.text import slugify
from django.core.validators import MinLengthValidator, MaxValueValidator, MinValueValidator

from django.urls import reverse
from django.contrib.auth.models import User

# Create your models here.
class Store(models.Model):
    title = models.CharField(max_length=200, unique=True, validators=[MinLengthValidator(20)])
    subtitle = models.TextField(max_length=200, validators=[MinLengthValidator(30)])
    created_at = models.DateField(auto_now_add =True)
    updated_at = models.DateField(auto_now=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to="products/")
    slug = models.SlugField(unique=True)
    
    def get_absolute_url(self):
        return reverse("product_details", args=[self.slug])
    
    def __str__(self):
        return f"{self.title}"
    
class CartItem(models.Model):
    product = models.ForeignKey(Store, on_delete=models.CASCADE)
    quantity = models.PositiveBigIntegerField(default=0)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    date_add = models.DateField(auto_now_add=True)
    
    def __str__(self):
        return f'{self.quantity} X {self.product.title}'