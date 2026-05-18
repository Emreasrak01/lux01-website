from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.http import HttpRequest, HttpResponse
from django.shortcuts import redirect, render
from django.urls import reverse

from .forms import GirisFormu, KayitFormu, ProfilFormu
from orders.models import PaymentProof


def giris(request: HttpRequest) -> HttpResponse:
    if request.user.is_authenticated:
        return redirect("accounts:panel")

    form = GirisFormu(request, data=request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.get_user()
        if user is not None:
            login(request, user)
            messages.success(request, "Başarıyla giriş yaptınız.")
            return redirect(request.GET.get("next") or reverse("accounts:panel"))
        messages.error(request, "Kullanıcı adı/e-posta veya şifre hatalı.")

    return render(request, "accounts/giris.html", {"form": form})


def kayit(request: HttpRequest) -> HttpResponse:
    if request.user.is_authenticated:
        return redirect("accounts:panel")

    form = KayitFormu(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        login(request, user)
        messages.success(request, "Hesabınız oluşturuldu, hoş geldiniz!")
        return redirect("accounts:panel")

    return render(request, "accounts/kayit.html", {"form": form})


@login_required
def cikis(request: HttpRequest) -> HttpResponse:
    logout(request)
    messages.success(request, "Oturumunuz sonlandırıldı.")
    return redirect("shop:anasayfa")


@login_required
def panel(request: HttpRequest) -> HttpResponse:
    if request.method == "POST":
        form = ProfilFormu(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, "Profil bilgileriniz güncellendi.")
            return redirect("accounts:panel")
    else:
        form = ProfilFormu(instance=request.user)

    siparisler = PaymentProof.objects.filter(user=request.user)
    return render(request, "accounts/panel.html", {
        "form": form, 
        "user_obj": request.user,
        "siparisler": siparisler
    })






