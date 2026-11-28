from django.test import TestCase
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Product


class ProductAPITests(APITestCase):
    def test_list_returns_all_seeded_products(self):
        response = self.client.get(reverse("product-list"))

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 20)
        self.assertEqual(Product.objects.count(), 20)

    def test_list_includes_storefront_fields(self):
        response = self.client.get(reverse("product-list"))
        product = response.data[0]

        for field in (
            "name",
            "slug",
            "subtitle",
            "description",
            "price",
            "rating",
            "review_count",
            "badge",
            "badge_label",
            "image_url",
            "source_url",
            "stock",
            "in_stock",
            "is_featured",
        ):
            self.assertIn(field, product)

        self.assertTrue(product["image_url"].startswith("http://testserver/static/"))

    def test_detail_uses_slug_lookup(self):
        product = Product.objects.first()
        response = self.client.get(
            reverse("product-detail", kwargs={"slug": product.slug})
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["slug"], product.slug)
        self.assertEqual(response.data["name"], product.name)

    def test_product_list_is_read_only(self):
        response = self.client.post(
            reverse("product-list"),
            {"name": "New product", "slug": "new-product", "price": "100.00"},
            format="json",
        )

        self.assertEqual(response.status_code, status.HTTP_405_METHOD_NOT_ALLOWED)


class StorefrontTests(TestCase):
    def test_storefront_page_renders(self):
        response = self.client.get(reverse("shop:storefront"))

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertContains(response, "Pop Mart Collection")
        self.assertContains(response, 'id="product-grid"')
