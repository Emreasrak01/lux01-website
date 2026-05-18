## Lux - Dijital Ürün ve Hizmet Satış Platformu

Bu proje, Django 4 tabanlı, PostgreSQL kullanan, tam kapsamlı bir **dijital oyun satış** platformudur.  
Tüm arayüz dili Türkçe olacak şekilde tasarlanmıştır ve siyah-beyaz, minimal, premium bir tasarıma sahiptir.

### Teknolojiler
- Django 4.x
- PostgreSQL
- Bootstrap 5 (dark tema, özelleştirilmiş SCSS/CSS)

### Özellikler
- Custom User Model (e-posta ile giriş desteği)
- Ürün ve kategori yönetimi
- Session tabanlı sepet sistemi
- Sipariş ve sipariş kalemleri
- İndirim ve çok satan ürün mantığı
- Arama ve fiyata göre filtreleme
- SEO uyumlu slug yapısı
- Özelleştirilmiş admin paneli

### Kurulum (Özet)
1. Sanal ortamı aktifleştir:
   - Windows: `venv\Scripts\activate`
2. Bağımlılıkları yükle:
   - `pip install -r requirements.txt`
3. `.env` dosyası oluştur (`.env.example` dosyasını referans al):
   - Veritabanı bilgileri (PostgreSQL)
   - `DEBUG`, `SECRET_KEY`, `ALLOWED_HOSTS` vb.
4. Migrasyonları çalıştır:
   - `python manage.py migrate`
5. Süper kullanıcı oluştur:
   - `python manage.py createsuperuser`
6. Geliştirme sunucusunu başlat:
   - `python manage.py runserver`

Detaylı yapılandırma ve kullanım için kod içi yorumlara bakabilirsiniz.






