from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils.translation import gettext_lazy as _


class User(AbstractUser):
    email = models.EmailField(_("E-posta adresi"), unique=True)
    phone_number = models.CharField(_("Telefon numarası"), max_length=20, blank=True, default="")

    class Meta:
        verbose_name = "Kullanıcı"
        verbose_name_plural = "Kullanıcılar"

    def __str__(self) -> str:
        return self.username or self.email






