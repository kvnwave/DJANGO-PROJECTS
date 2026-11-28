from django.shortcuts import render
from rest_framework import viewsets

from .models import Product
from .serializers import ProductSerializer


class ProductViewSet(viewsets.ReadOnlyModelViewSet):
    """Public read-only product catalog for the storefront."""

    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    lookup_field = "slug"


def storefront(request):
    return render(request, "shop/storefront.html")
