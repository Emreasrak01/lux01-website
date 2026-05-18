"""Site genelinde kullanılan kategori context'i."""
from django.db.models import Prefetch

from .models import Category


def category_list(request):
    """
    Üst kategoriler ve alt kategorileri tek seferde prefetch eder.
    Template'lere döndürür:
        - top_categories : Üst kategoriler (parent=None) — children listesi prefetched
        - all_categories : Tüm kategoriler (geriye uyumluluk için)
    """
    children_qs = Category.objects.order_by('name')
    top_categories = (
        Category.objects
        .filter(parent__isnull=True)
        .prefetch_related(Prefetch('children', queryset=children_qs))
        .order_by('name')
    )
    return {
        'top_categories': top_categories,
        'all_categories': Category.objects.all(),
    }
