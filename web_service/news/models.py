from django.db import models
from django.contrib.auth.models import User
from django.utils.text import slugify

class ProductManager(models.Manager):
    def for_user(self, user):
        """Возвращает товары доступные для конкретного пользователя по возрасту"""
        if hasattr(user, 'profile') and user.profile.age >= 18:
            return super().get_queryset()
        return super().get_queryset().exclude(age_rating='18+')

class Product(models.Model):
    class Category(models.TextChoices):
        ELECTRONICS = 'EL', 'Electronics'
        HOME_APPLIANCE = 'HA', 'Home Appliance'
        TOYS = 'TO', 'Toys'
        BOOKS = 'BO', 'Books'
        FASHION = 'FA', 'Fashion'

    class AgeRating(models.TextChoices):
        ALL = '0+', '0+'
        ADULT = '18+', '18+'

    name = models.CharField(max_length=250)
    slug = models.SlugField(max_length=250, unique=True)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField(default=0)
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    category = models.CharField(max_length=2, choices=Category.choices, default=Category.ELECTRONICS)
    age_rating = models.CharField(max_length=3, choices=AgeRating.choices, default=AgeRating.ALL)
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='products')

    objects = models.Manager()  # стандартный
    available = ProductManager()  # доступные товары для пользователя

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
            # проверить уникальность
            original_slug = self.slug
            i = 1
            while Product.objects.filter(slug=self.slug).exists():
                self.slug = f"{original_slug}-{i}"
                i += 1
        super().save(*args, **kwargs)

    class Meta:
        ordering = ['-created']
        indexes = [models.Index(fields=['-created']),]

    def __str__(self):
        return self.name
