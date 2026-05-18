from django.db import models
from django.conf import settings
from django.urls import reverse

class Category(models.Model):
    name = models.CharField(max_length=200, db_index=True)
    slug = models.SlugField(max_length=200, unique=True)
    icon_class = models.CharField(max_length=50, blank=True, null=True, help_text="Örn: bi-controller")
    product_detail_title = models.CharField(
        "Ürün Detay Başlığı",
        max_length=200,
        blank=True,
        help_text="Ürün detay sayfasındaki açıklama kutusunun başlığı. Boş bırakılırsa kategori adı kullanılır.",
    )
    product_detail_description = models.TextField(
        "Ürün Detay Açıklaması",
        blank=True,
        help_text="Bu kategoriye bağlı ürünlerin detay sayfasında gösterilecek açıklama metni.",
    )

    # ✅ YENİ: Alt kategori desteği
    parent = models.ForeignKey(
        'self',
        null=True,
        blank=True,
        related_name='children',
        on_delete=models.CASCADE,
        verbose_name='Üst Kategori'
    )

    class Meta:
        ordering = ('name',)
        verbose_name = 'Kategori'
        verbose_name_plural = 'Kategoriler'

    def __str__(self):
        if self.parent:
            return f"{self.parent.name} → {self.name}"
        return self.name

    def get_absolute_url(self):
        return reverse('shop:kategori', args=[self.slug])

    def is_parent(self):
        return self.parent is None

    @property
    def has_children(self):
        # `self.children.all()` prefetch cache'ini kullanır (varsa), ek sorgu üretmez.
        return bool(self.children.all())


class Product(models.Model):
    category = models.ForeignKey(Category, related_name='products', on_delete=models.CASCADE)
    name = models.CharField(max_length=200, db_index=True)
    slug = models.SlugField(max_length=200, db_index=True)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='products/', blank=True, null=True, verbose_name='Ürün Görseli')
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField(default=10)
    available = models.BooleanField(default=True)
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ('name',)
        indexes = [
            models.Index(fields=['id', 'slug']),
        ]
        verbose_name = 'Ürün'
        verbose_name_plural = 'Ürünler'

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('shop:urun_detay', args=[self.slug])

    @property
    def average_rating(self):
        reviews = self.reviews.all()
        if reviews.exists():
            return sum([r.rating for r in reviews]) / reviews.count()
        return 0


class Review(models.Model):
    product = models.ForeignKey(Product, related_name='reviews', on_delete=models.CASCADE)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, related_name='reviews', on_delete=models.CASCADE)
    rating = models.IntegerField(choices=[(i, str(i)) for i in range(1, 6)])
    comment = models.TextField()
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ('-created',)
        verbose_name = 'Değerlendirme'
        verbose_name_plural = 'Değerlendirmeler'

    def __str__(self):
        return f'{self.product.name} - {self.user.username} ({self.rating}/5)'


class Slider(models.Model):
    """Ana sayfa slider/banner alanı için yönetilebilir slaytlar."""

    THEME_CHOICES = [
        ('gaming', 'Mavi (Gaming)'),
        ('social', 'Pembe / Mor (Sosyal Medya)'),
        ('epin', 'Yeşil (E-pin / Anında)'),
        ('dark', 'Koyu Lacivert'),
        ('amber', 'Amber / Turuncu'),
    ]

    title = models.CharField('Başlık', max_length=120)
    subtitle = models.CharField('Alt Başlık', max_length=240, blank=True)
    tag = models.CharField('Üst Etiket', max_length=60, blank=True,
                           help_text='Örn: "Yeni Sezon", "Kampanya"')
    icon_class = models.CharField('Bootstrap Icon Sınıfı', max_length=60, blank=True,
                                  help_text='Örn: bi-controller, bi-gift-fill')
    image = models.ImageField('Arka Plan Görseli', upload_to='sliders/', blank=True, null=True,
                              help_text='Opsiyonel — yüklenirse ikon yerine görsel kullanılır')
    button_text = models.CharField('Buton Metni', max_length=40, default='Hemen İncele')
    button_url = models.CharField('Buton URL', max_length=300, default='#products-container',
                                  help_text='Tam URL veya site içi (#products-container, /kategori/steam/ gibi)')
    theme = models.CharField('Tema', max_length=20, choices=THEME_CHOICES, default='gaming')
    order = models.PositiveIntegerField('Sıra', default=0,
                                        help_text='Küçük rakam önce gösterilir')
    is_active = models.BooleanField(
        'Aktif',
        default=True,
        help_text='Kapalıysa bu kayıt ana sayfa sliderında gösterilmez.',
    )
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ('order', 'id')
        verbose_name = 'Slider'
        verbose_name_plural = 'Sliderlar'

    def __str__(self):
        return self.title
