from django.http import HttpRequest, HttpResponse, JsonResponse
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from django.template.loader import render_to_string

from .image_utils import get_thumbnail_url
from .models import Category, Product, Review, Slider

ANASAYFA_KATEGORI_URUN_ADET = 6
LISTE_SAYFA_URUN_ADET = 16
KATEGORI_ALIASLARI = {
    "steam": ["steam", "pc-oyunlari"],
    "insta": ["instagram", "instagram-begeni"],
    "ins": ["instagram", "instagram-begeni"],
    "instagram": ["instagram", "instagram-begeni"],
    "tik": ["tiktok", "tiktok-izlenme"],
    "tt": ["tiktok", "tiktok-izlenme"],
    "tiktok": ["tiktok", "tiktok-izlenme"],
    "yt": ["youtube", "youtube-abone"],
    "you": ["youtube", "youtube-abone"],
    "youtube": ["youtube", "youtube-abone"],
    "x": ["twitter", "x-twitter", "x"],
    "twitter": ["twitter", "x-twitter", "x"],
}
ARAMA_KARAKTER_CEVIRISI = str.maketrans({
    "ç": "c",
    "ğ": "g",
    "ı": "i",
    "ö": "o",
    "ş": "s",
    "ü": "u",
})


def urun_grubu_eslesir(urun: Product, anahtarlar: list[str]) -> bool:
    kategori = urun.category
    metin = arama_normalize(
        f"{urun.name} {urun.description} {kategori.name if kategori else ''} {kategori.slug if kategori else ''}"
    )
    return any(anahtar in metin for anahtar in anahtarlar)


def anasayfa_urun_bolumleri(urunler: list[Product]) -> list[dict]:
    sosyal_anahtarlar = ["instagram", "tiktok", "tik tok", "youtube", "twitter", "x hizmet"]
    oyun_anahtarlar = ["steam", "oyun", "playstation", "konsol", "pc oyun"]
    ai_anahtarlar = ["generateai", "generate ai", "yapay zeka", " ai ", "chatgpt"]

    sosyal_urunler = [urun for urun in urunler if urun_grubu_eslesir(urun, sosyal_anahtarlar)]
    oyun_urunler = [urun for urun in urunler if urun_grubu_eslesir(urun, oyun_anahtarlar)]
    ai_urunler = [urun for urun in urunler if urun_grubu_eslesir(urun, ai_anahtarlar)]
    yeni_urunler = sorted(urunler, key=lambda urun: urun.created, reverse=True)
    kampanyali_urunler = sorted(urunler, key=lambda urun: urun.price)

    return [
        {
            "key": "cok-satanlar",
            "title": "Çok Satanlar",
            "subtitle": "En çok tercih edilen dijital ürünler ve sosyal medya paketleri.",
            "icon": "bi-stars",
            "products": urunler[:8],
        },
        {
            "key": "sosyal-medya-paketleri",
            "title": "Sosyal Medya Paketleri",
            "subtitle": "Instagram, TikTok, YouTube ve Twitter / X hizmetleri.",
            "icon": "bi-graph-up-arrow",
            "products": sosyal_urunler[:8],
        },
        {
            "key": "oyun-steam-urunleri",
            "title": "Oyun ve Steam Ürünleri",
            "subtitle": "Steam ve oyun kategorilerindeki öne çıkan ürünler.",
            "icon": "bi-steam",
            "products": oyun_urunler[:8],
        },
        {
            "key": "generateai-araclari",
            "title": "GenerateAI Araçları",
            "subtitle": "AI araçları ve üretken yapay zeka servisleri.",
            "icon": "bi-cpu",
            "products": ai_urunler[:8],
            "empty_text": "GenerateAI ürünleri yakında bu vitrinde listelenecek.",
        },
        {
            "key": "yeni-eklenenler",
            "title": "Yeni Eklenenler",
            "subtitle": "Mağazaya son eklenen ürünler.",
            "icon": "bi-lightning-charge",
            "products": yeni_urunler[:8],
        },
        {
            "key": "kampanyali-urunler",
            "title": "Kampanyalı Ürünler",
            "subtitle": "Uygun fiyatlı ve öne çıkarılan fırsatlar.",
            "icon": "bi-tags",
            "products": kampanyali_urunler[:8],
        },
    ]


def arama_normalize(metin: str) -> str:
    return metin.casefold().translate(ARAMA_KARAKTER_CEVIRISI).strip()


def kategori_ve_alt_kategori_idleri(kategori: Category) -> list[int]:
    kategori_idleri = [kategori.id]
    bekleyen_idler = [kategori.id]

    while bekleyen_idler:
        alt_idler = list(
            Category.objects.filter(parent_id__in=bekleyen_idler).values_list("id", flat=True)
        )
        kategori_idleri.extend(alt_idler)
        bekleyen_idler = alt_idler

    return kategori_idleri


def kategori_getir(slug: str) -> Category:
    kategori = Category.objects.filter(slug=slug).first()
    if kategori:
        return kategori

    for alias_slug in KATEGORI_ALIASLARI.get(slug, []):
        kategori = Category.objects.filter(slug=alias_slug).first()
        if kategori:
            return kategori

    kategori = Category.objects.filter(slug__icontains=slug).order_by("parent_id", "name").first()
    if kategori:
        return kategori

    return get_object_or_404(Category, slug=slug)


def kategori_urun_detay_icerigi(kategori: Category) -> dict[str, str]:
    title = kategori.product_detail_title or kategori.name
    description = kategori.product_detail_description
    return {"title": title, "description": description}


def arama_kategori_idleri(sorgu: str) -> list[int]:
    normalize_sorgu = arama_normalize(sorgu)
    if len(normalize_sorgu) < 2:
        return []

    sluglar = set()
    for alias, alias_sluglari in KATEGORI_ALIASLARI.items():
        normalize_alias = arama_normalize(alias)
        if normalize_alias.startswith(normalize_sorgu) or normalize_sorgu.startswith(normalize_alias):
            sluglar.update(alias_sluglari)

    kategori_idleri = set()
    for kategori in Category.objects.filter(slug__in=sluglar):
        kategori_idleri.update(kategori_ve_alt_kategori_idleri(kategori))

    for kategori in Category.objects.all():
        normalize_ad = arama_normalize(kategori.name)
        normalize_slug = arama_normalize(kategori.slug)
        if normalize_sorgu in normalize_ad or normalize_sorgu in normalize_slug:
            kategori_idleri.update(kategori_ve_alt_kategori_idleri(kategori))

    return list(kategori_idleri)


def anasayfa(request: HttpRequest) -> HttpResponse:
    kategoriler = list(Category.objects.all().order_by("name"))
    for kategori in kategoriler:
        qs = Product.objects.filter(category=kategori, available=True).order_by("id")
        kategori.home_urun_toplam = qs.count()
        kategori.home_urunler = list(qs[:ANASAYFA_KATEGORI_URUN_ADET])
        kategori.home_daha_fazla_var = kategori.home_urun_toplam > ANASAYFA_KATEGORI_URUN_ADET
    vitrin_urunleri = list(
        Product.objects.filter(available=True)
        .select_related("category")
        .order_by("id")
    )
    admin_sliders = list(
        Slider.objects.filter(is_active=True).order_by("order", "id")
    )
    return render(
        request,
        "shop/anasayfa.html",
        {
            "kategoriler": kategoriler,
            "admin_sliders": admin_sliders,
            "anasayfa_urun_bolumleri": anasayfa_urun_bolumleri(vitrin_urunleri),
        },
    )


def anasayfa_daha_fazla(request: HttpRequest, slug: str) -> JsonResponse:
    """Ana sayfa: kategoriye göre sonraki ürünleri JSON HTML ile döndürür."""
    try:
        offset = max(0, int(request.GET.get("offset", 0)))
    except (TypeError, ValueError):
        offset = 0

    kategori = get_object_or_404(Category, slug=slug)
    qs = Product.objects.filter(category=kategori, available=True).order_by("id")
    total = qs.count()
    urunler = list(qs[offset : offset + ANASAYFA_KATEGORI_URUN_ADET])
    yeni_offset = offset + len(urunler)
    has_more = yeni_offset < total

    html = "".join(
        render_to_string(
            "shop/partials/urun_card_anasayfa.html",
            {"urun": urun, "kategori": kategori},
            request=request,
        )
        for urun in urunler
    )

    return JsonResponse({"html": html, "has_more": has_more, "next_offset": yeni_offset})

def sss(request: HttpRequest) -> HttpResponse:
    return render(request, "shop/sss.html")

def iade(request: HttpRequest) -> HttpResponse:
    return render(request, "shop/iade.html")

def gizlilik(request: HttpRequest) -> HttpResponse:
    return render(request, "shop/gizlilik.html")

def kullanım(request: HttpRequest) -> HttpResponse:
    return render(request, "shop/kullanım.html")


def kategori_detay(request: HttpRequest, slug: str) -> HttpResponse:
    kategori = kategori_getir(slug)
    kategori_idleri = kategori_ve_alt_kategori_idleri(kategori)
    qs = (
        Product.objects.filter(category_id__in=kategori_idleri, available=True)
        .select_related("category")
        .order_by("category__name", "id")
    )
    page_obj = Paginator(qs, LISTE_SAYFA_URUN_ADET).get_page(request.GET.get("page"))
    return render(request, "shop/kategori.html", {
        "kategori": kategori,
        "urunler": page_obj.object_list,
        "page_obj": page_obj,
    })


def urun_detay(request: HttpRequest, slug: str) -> HttpResponse:
    urun = get_object_or_404(
        Product.objects.select_related("category"),
        slug=slug,
        available=True,
    )
    yorumlar = urun.reviews.select_related('user').all()
    kullanici_yorum_yapti = False
    kategori_detay_icerigi = kategori_urun_detay_icerigi(urun.category)

    if request.user.is_authenticated:
        kullanici_yorum_yapti = yorumlar.filter(user=request.user).exists()

    return render(request, "shop/urun_detay.html", {
        "urun": urun,
        "yorumlar": yorumlar,
        "kullanici_yorum_yapti": kullanici_yorum_yapti,
        "kategori_detay_icerigi": kategori_detay_icerigi,
    })


@login_required
def yorum_ekle(request: HttpRequest, slug: str) -> HttpResponse:
    urun = get_object_or_404(Product, slug=slug, available=True)

    if request.method == 'POST':
        rating = request.POST.get('rating')
        comment = request.POST.get('comment', '').strip()

        # Daha önce yorum yapmış mı?
        if urun.reviews.filter(user=request.user).exists():
            messages.error(request, "Bu ürüne zaten yorum yaptınız.")
            return redirect('shop:urun_detay', slug=slug)

        if not rating or not comment:
            messages.error(request, "Lütfen puan ve yorum alanlarını doldurun.")
            return redirect('shop:urun_detay', slug=slug)

        Review.objects.create(
            product=urun,
            user=request.user,
            rating=int(rating),
            comment=comment,
        )
        messages.success(request, "Yorumunuz başarıyla eklendi!")

    return redirect('shop:urun_detay', slug=slug)


def arama(request: HttpRequest) -> HttpResponse:
    sorgu = request.GET.get("q", "").strip()
    urunler = []
    page_obj = None
    toplam_sonuc = 0

    if sorgu:
        kategori_idleri = arama_kategori_idleri(sorgu)
        qs = Product.objects.filter(
            Q(name__icontains=sorgu) |
            Q(description__icontains=sorgu) |
            Q(category__name__icontains=sorgu) |
            Q(category_id__in=kategori_idleri),
            available=True
        ).select_related("category").order_by("name")
        page_obj = Paginator(qs, LISTE_SAYFA_URUN_ADET).get_page(request.GET.get("page"))
        urunler = page_obj.object_list
        toplam_sonuc = page_obj.paginator.count

    return render(request, "shop/arama.html", {
        "sorgu": sorgu,
        "urunler": urunler,
        "page_obj": page_obj,
        "toplam_sonuc": toplam_sonuc,
    })


def arama_onizleme(request: HttpRequest) -> JsonResponse:
    """Navbar canlı arama: ürün adı, fiyat, küçük görsel URL."""
    sorgu = request.GET.get("q", "").strip()
    if len(sorgu) < 2:
        return JsonResponse({"results": []})

    kategori_idleri = arama_kategori_idleri(sorgu)
    qs = (
        Product.objects.filter(
            Q(name__icontains=sorgu)
            | Q(description__icontains=sorgu)
            | Q(category__name__icontains=sorgu)
            | Q(category_id__in=kategori_idleri),
            available=True,
        )
        .select_related("category")
        .order_by("name")[:10]
    )
    results = []
    for p in qs:
        results.append({
            "name": p.name,
            "url": p.get_absolute_url(),
            "thumb": get_thumbnail_url(p.image, "88x88") if p.image else "",
            "price": str(p.price),
        })
    return JsonResponse({"results": results})
