from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


class Product(models.Model):
    """A single collectible product shown in the storefront and API."""

    class Badge(models.TextChoices):
        BEST_SELLER = "best-seller", "Best Seller"
        NEW = "new", "New"
        LIMITED = "limited", "Limited"

    name = models.CharField(max_length=140)
    slug = models.SlugField(max_length=160, unique=True)
    subtitle = models.CharField(max_length=140, blank=True)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    rating = models.DecimalField(
        max_digits=2,
        decimal_places=1,
        default=5.0,
        validators=[MinValueValidator(0), MaxValueValidator(5)],
    )
    review_count = models.PositiveIntegerField(default=0)
    badge = models.CharField(max_length=20, choices=Badge.choices, blank=True)
    image = models.CharField(
        max_length=200,
        help_text="Path under static/, for example img/products/example.webp",
    )
    source_url = models.URLField(blank=True)
    stock = models.PositiveIntegerField(default=0)
    is_featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ("-is_featured", "name")

    def __str__(self):
        return self.name

    @property
    def in_stock(self):
        return self.stock > 0
