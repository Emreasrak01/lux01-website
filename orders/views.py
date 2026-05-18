from django.contrib.auth.decorators import login_required
from django.http import HttpRequest, HttpResponse
from django.shortcuts import redirect, render


@login_required
def siparis_olustur(request: HttpRequest) -> HttpResponse:
    """Ödeme/sipariş oluşturma sayfası için placeholder."""
    # Burada ileride sepetten siparişe dönüştürme mantığı eklenecek.
    return render(request, "orders/odeme.html")


@login_required
def siparis_tamamlandi(request: HttpRequest, siparis_id: int) -> HttpResponse:
    return render(request, "orders/tamamlandi.html", {"siparis_id": siparis_id})






