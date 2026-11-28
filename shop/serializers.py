from django.templatetags.static import static
from rest_framework import serializers

from .models import Product


class ProductSerializer(serializers.ModelSerializer):
    image_url = serializers.SerializerMethodField()
    badge_label = serializers.CharField(source="get_badge_display", read_only=True)
    in_stock = serializers.BooleanField(read_only=True)

    class Meta:
        model = Product
        fields = (
            "id",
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
        )

    def get_image_url(self, obj):
        if not obj.image:
            return ""
        url = static(obj.image)
        request = self.context.get("request")
        return request.build_absolute_uri(url) if request else url
