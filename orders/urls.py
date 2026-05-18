from django.urls import path

from . import views

app_name = "orders"

urlpatterns = [
    path("olustur/", views.siparis_olustur, name="olustur"),
    path("tamamlandi/<int:siparis_id>/", views.siparis_tamamlandi, name="tamamlandi"),
]






