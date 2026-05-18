from django.db import models
from django.conf import settings

class PaymentProof(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, verbose_name="Kullanıcı")
    total_amount = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Toplam Tutar")
    items_summary = models.TextField(verbose_name="Sepet Özeti")
    target_links = models.TextField(blank=True, verbose_name="Müşteri Linkleri")
    receipt_image = models.ImageField(upload_to='receipts/', verbose_name="Dekont Görseli")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Yükleme Tarihi")
    is_approved = models.BooleanField(default=False, verbose_name="Onaylandı mı?")

    class Meta:
        verbose_name = "Ödeme Dekontu"
        verbose_name_plural = "Ödeme Dekontları"
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.user.username} - {self.total_amount} TL - {self.created_at.strftime('%d.%m.%Y %H:%M')}"
