from django.urls import path

from . import views

app_name = "shop"

urlpatterns = [
    path("", views.anasayfa, name="anasayfa"),
    path(
        "kategori/<slug:slug>/anasayfa-daha-fazla/",
        views.anasayfa_daha_fazla,
        name="anasayfa_daha_fazla",
    ),
    path("kategori/<slug:slug>/", views.kategori_detay, name="kategori"),
    path("urun/<slug:slug>/", views.urun_detay, name="urun_detay"),
    path("arama/", views.arama, name="arama"),
    path("arama/onizleme/", views.arama_onizleme, name="arama_onizleme"),
    path("sss/",views.sss, name="sss" ),
    path("iade",views.iade,name="iade"),
    path("gizlilik",views.gizlilik,name="gizlilik"),
    path('urun/<slug:slug>/yorum/', views.yorum_ekle, name='yorum_ekle'),
    path("kullanım",views.kullanım,name="kullanım")
]






