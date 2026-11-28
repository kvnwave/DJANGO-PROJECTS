from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("landing.urls")),
    path("accounts/", include("accounts.urls")),
    path("students/", include("students.urls")),
    path("facebook/", include("facebook.urls")),
    path("shop/", include("shop.urls")),
    path("api/", include("shop.api_urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
