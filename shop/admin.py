from django.contrib import admin
from django.utils.html import format_html
from .models import Category, Product, Review, Slider

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'parent', 'slug', 'icon_class']
    list_filter = ['parent']
    search_fields = ['name', 'slug', 'product_detail_title', 'product_detail_description']
    list_select_related = ['parent']
    prepopulated_fields = {'slug': ('name',)}
    fieldsets = (
        ('Temel Bilgiler', {
            'fields': ('name', 'slug', 'parent', 'icon_class')
        }),
        ('Ürün Detay Sayfası Açıklaması', {
            'fields': ('product_detail_title', 'product_detail_description'),
            'description': 'Bu metin, bu kategoriye bağlı ürünlerin detay sayfasındaki Ürün Açıklaması sekmesinde gösterilir.',
        }),
    )

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['gorsel_onizleme', 'name', 'slug', 'price', 'stock', 'available', 'created', 'updated']
    list_filter = ['available', 'created', 'updated', 'category']
    list_editable = ['price', 'stock', 'available']
    prepopulated_fields = {'slug': ('name',)}
    readonly_fields = ['gorsel_buyuk_onizleme', 'created', 'updated']
    fieldsets = (
        ('Temel Bilgiler', {
            'fields': ('category', 'name', 'slug', 'description')
        }),
        ('Görsel', {
            'fields': ('image', 'gorsel_buyuk_onizleme'),
        }),
        ('Fiyat & Stok', {
            'fields': ('price', 'stock', 'available')
        }),
        ('Tarihler', {
            'fields': ('created', 'updated'),
            'classes': ('collapse',)
        }),
    )

    @admin.display(description='Görsel')
    def gorsel_onizleme(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="width:50px; height:50px; object-fit:cover; border-radius:6px;" />',
                obj.image.url
            )
        return format_html('<span style="color:#aaa;">{}</span>', '—')

    @admin.display(description='Görsel Önizleme')
    def gorsel_buyuk_onizleme(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="max-width:300px; max-height:300px; object-fit:contain; border-radius:8px; border:1px solid #ddd; padding:4px;" />',
                obj.image.url
            )
        return 'Henüz görsel yüklenmedi.'

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ['product', 'user', 'rating', 'created']
    list_filter = ['created', 'rating']


@admin.register(Slider)
class SliderAdmin(admin.ModelAdmin):
    list_display = ['gorsel_onizleme', 'title', 'tag', 'theme', 'order', 'is_active', 'created']
    # is_active list_editable değil: liste kaydında checkbox POST sorunları pasifleştirebiliyor.
    list_editable = ['order']
    list_filter = ['is_active', 'theme', 'created']
    search_fields = ['title', 'subtitle', 'tag']
    fieldsets = (
        ('İçerik', {
            'fields': ('tag', 'title', 'subtitle')
        }),
        ('Görsel / İkon', {
            'fields': ('image', 'icon_class'),
            'description': 'Görsel yüklerseniz ikon yerine onu kullanır. İkon için: <code>bi-controller</code>, '
                           '<code>bi-gift-fill</code> gibi Bootstrap Icons sınıfı yazın.',
        }),
        ('Buton', {
            'fields': ('button_text', 'button_url')
        }),
        ('Görünüm & Sıra', {
            'fields': ('theme', 'order', 'is_active')
        }),
    )

    @admin.display(description='Önizleme')
    def gorsel_onizleme(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="width:80px; height:42px; object-fit:cover; border-radius:6px;" />',
                obj.image.url
            )
        if obj.icon_class:
            return format_html(
                '<span style="display:inline-flex;align-items:center;justify-content:center;'
                'width:80px;height:42px;background:#1e3a8a;border-radius:6px;color:#fff;font-size:1.2rem;">'
                '<i class="bi {}"></i></span>',
                obj.icon_class
            )
        return format_html('<span style="color:#aaa;">—</span>')
