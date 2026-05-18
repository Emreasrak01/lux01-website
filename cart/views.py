import unicodedata

from django.http import HttpRequest, HttpResponse
from django.http import JsonResponse
from django.shortcuts import redirect, render, get_object_or_404
from django.views.decorators.http import require_POST
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from shop.models import Product
from orders.models import PaymentProof
from .cart import Cart


SOCIAL_TARGET_PLATFORMS = ("tiktok", "tik tok", "instagram", "twitter", "youtube")


def _normalize_text(value):
    normalized = unicodedata.normalize("NFKD", value.casefold().replace("ı", "i"))
    return "".join(char for char in normalized if not unicodedata.combining(char))


def _product_target_source(product):
    category_name = product.category.name if product.category else ""
    return _normalize_text(f"{product.name} {category_name}")


def _requires_target_link(product):
    source = _product_target_source(product)
    return any(platform in source for platform in SOCIAL_TARGET_PLATFORMS)


def _target_link_label(product):
    source = _product_target_source(product)
    if any(keyword in source for keyword in ("takipci", "follower", "abone")):
        return "Hesap linki"
    if any(keyword in source for keyword in ("izlenme", "goruntulenme", "view", "views", "video")):
        return "Video linki"
    if any(keyword in source for keyword in ("begeni", "like", "yorum", "comment", "paylas", "kaydet", "save")):
        return "Gönderi / video linki"
    return "Hedef link / kullanıcı adı"


def _target_link_placeholder(label):
    if label == "Hesap linki":
        return "Profil linki veya kullanıcı adı"
    if label == "Video linki":
        return "Video linkini yapıştırın"
    if label == "Gönderi / video linki":
        return "Gönderi veya video linkini yapıştırın"
    return "Link veya kullanıcı adı"


def _prepare_checkout_items(cart, posted_data=None):
    checkout_items = []
    for item in cart:
        product = item.get("product")
        if product is None:
            continue

        requires_target_link = _requires_target_link(product)
        label = _target_link_label(product)
        field_name = f"target_link_{product.id}"
        item["requires_target_link"] = requires_target_link
        item["target_label"] = label
        item["target_field_name"] = field_name
        item["target_placeholder"] = _target_link_placeholder(label)
        item["target_value"] = (posted_data.get(field_name, "").strip() if posted_data else "")
        checkout_items.append(item)
    return checkout_items


def _build_target_links_summary(cart_items):
    lines = []
    missing_products = []
    for item in cart_items:
        target_value = item.get("target_value", "").strip()
        if not target_value:
            missing_products.append(item["product"].name)
            continue
        lines.append(f"{item['product'].name} - {item['target_label']}: {target_value}")
    return "\n".join(lines), missing_products


def sepet_goruntule(request: HttpRequest) -> HttpResponse:
    cart = Cart(request)
    return render(request, "cart/sepet.html", {"cart": cart})


@require_POST
def sepete_ekle(request: HttpRequest, urun_id: int) -> HttpResponse:
    cart = Cart(request)
    product = get_object_or_404(Product, id=urun_id)
    cart.add(product=product)
    return redirect("cart:detay")


def sepetten_kaldir(request: HttpRequest, urun_id: int) -> HttpResponse:
    cart = Cart(request)
    product = get_object_or_404(Product, id=urun_id)
    cart.remove(product)
    return redirect("cart:detay")


def sepet_temizle(request: HttpRequest) -> HttpResponse:
    cart = Cart(request)
    cart.clear()
    return redirect("cart:detay")


@login_required
def odeme(request: HttpRequest) -> HttpResponse:
    cart = Cart(request)
    if len(cart) == 0:
        return redirect("cart:detay")

    cart_items = _prepare_checkout_items(cart, request.POST if request.method == 'POST' else None)
    if not cart_items:
        messages.error(request, "Sepetinizdeki ürünlerden biri artık mevcut değil.")
        return redirect("cart:detay")
    
    if request.method == 'POST':
        receipt = request.FILES.get('receipt_image')
        target_items = [item for item in cart_items if item["requires_target_link"]]
        target_links, missing_targets = _build_target_links_summary(target_items)

        if missing_targets:
            messages.error(request, "Lütfen şu ürünler için hedef linki girin: " + ", ".join(missing_targets))
        elif receipt:
            # Sepet özeti oluştur
            items = []
            for item in cart_items:
                items.append(f"{item['product'].name} x {item['quantity']} ({item['price']} TL)")
            summary = "\n".join(items)
            
            # Ödeme kaydı oluştur
            PaymentProof.objects.create(
                user=request.user,
                total_amount=cart.get_total_price(),
                items_summary=summary,
                target_links=target_links,
                receipt_image=receipt
            )
            
            # Sepeti temizle
            cart.clear()
            messages.success(request, "Ödemeniz alındı! Dekontunuz incelendikten sonra siparişiniz onaylanacaktır.")
            return redirect("shop:anasayfa")
        else:
            messages.error(request, "Lütfen bir dekont dosyası seçin.")
            
    target_items = [item for item in cart_items if item["requires_target_link"]]
    return render(request, "cart/odeme.html", {"cart": cart, "cart_items": cart_items, "target_items": target_items})


@require_POST
def guncelle(request, product_id):
    cart = Cart(request)
    action = request.POST.get('action')
    
    product = get_object_or_404(Product, id=product_id)
    
    if action == 'artir':
        cart.artir(product)
    elif action == 'azalt':
        cart.azalt(product)
    
    item = cart.get_item(product_id)
    return JsonResponse({
        'quantity': item['quantity'] if item else 0,
        'item_total': float(item['total_price']) if item else 0,
        'cart_total': float(cart.get_total_price()),  # ← Decimal → float
        'removed': item is None
    })






