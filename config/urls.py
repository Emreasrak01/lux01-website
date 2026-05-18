from django.contrib import admin
from django.urls import include, path
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("yonetim/", admin.site.urls),
    path("hesap/", include(("accounts.urls", "accounts"), namespace="accounts")),
    path("sepet/", include(("cart.urls", "cart"), namespace="cart")),
    path("siparis/", include(("orders.urls", "orders"), namespace="orders")),
    path("", include(("shop.urls", "shop"), namespace="shop")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
