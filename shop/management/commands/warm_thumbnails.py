from django.core.management.base import BaseCommand

from shop.image_utils import get_thumbnail_url
from shop.models import Product, Slider


PRODUCT_SIZES = ("420x260", "360x200", "520x270", "128x128", "88x88", "900x900")
SLIDER_SIZES = ("1600x600",)


class Command(BaseCommand):
    help = "Ürün ve slider görselleri için cache'lenen WebP thumbnail dosyalarını oluşturur."

    def handle(self, *args, **options):
        created = 0

        for product in Product.objects.exclude(image="").only("id", "image"):
            for size in PRODUCT_SIZES:
                if get_thumbnail_url(product.image, size):
                    created += 1

        for slider in Slider.objects.exclude(image="").only("id", "image"):
            for size in SLIDER_SIZES:
                if get_thumbnail_url(slider.image, size):
                    created += 1

        self.stdout.write(self.style.SUCCESS(f"Thumbnail hazırlığı tamamlandı. İşlenen varyant: {created}"))
