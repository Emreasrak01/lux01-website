from django.urls import path

from . import views

app_name = "cart"

urlpatterns = [
    path("", views.sepet_goruntule, name="detay"),
    path("ekle/<int:urun_id>/", views.sepete_ekle, name="ekle"),
    path("kaldir/<int:urun_id>/", views.sepetten_kaldir, name="kaldir"),
    path("temizle/", views.sepet_temizle, name="temizle"),
    path("odeme/", views.odeme, name="odeme"),
    path('guncelle/<int:product_id>/', views.guncelle, name='guncelle'),
]






