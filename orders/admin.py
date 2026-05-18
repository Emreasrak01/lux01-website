from django.contrib import admin
from .models import PaymentProof

@admin.register(PaymentProof)
class PaymentProofAdmin(admin.ModelAdmin):
    list_display = ('user', 'total_amount', 'target_links_preview', 'created_at', 'is_approved')
    list_filter = ('is_approved', 'created_at')
    search_fields = ('user__username', 'items_summary', 'target_links')
    readonly_fields = ('created_at',)

    @admin.display(description='Müşteri Linkleri')
    def target_links_preview(self, obj):
        if not obj.target_links:
            return '-'
        text = obj.target_links.replace('\n', ' | ')
        return text[:80] + ('...' if len(text) > 80 else '')
