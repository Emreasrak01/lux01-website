import os
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env")

SECRET_KEY = os.getenv("SECRET_KEY", "DEVELOPMENT-SECRET-KEY-DEGISTIRIN")

DEBUG = os.getenv("DEBUG", "True") == "True"

ALLOWED_HOSTS: list[str] = os.getenv("ALLOWED_HOSTS", "127.0.0.1,localhost").split(",")

INSTALLED_APPS = [
    'jazzmin',
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    # Proje uygulamaları
    "accounts",
    "shop",
    "cart",
    "orders",
    "core",
]
STATICFILES_DIRS = [BASE_DIR / "static"]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "config.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
                "cart.context_processors.cart",
                "core.context_processors.site_settings",
                "shop.context_processors.category_list",
            ],
        },
    },
]

WSGI_APPLICATION = "config.wsgi.application"


DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}

AUTH_USER_MODEL = "accounts.User"

AUTH_PASSWORD_VALIDATORS = [
    {
        "NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.MinimumLengthValidator",
        "OPTIONS": {"min_length": 8},
    },
    {
        "NAME": "django.contrib.auth.password_validation.CommonPasswordValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.NumericPasswordValidator",
    },
]

LANGUAGE_CODE = "tr-tr"

TIME_ZONE = "Europe/Istanbul"

USE_I18N = True

USE_TZ = True

STATIC_URL = "/static/"
STATIC_ROOT = BASE_DIR / "staticfiles"
STATICFILES_DIRS = [BASE_DIR / "static"]

MEDIA_URL = "/media/"
MEDIA_ROOT = BASE_DIR / "media"

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

LOGIN_URL = "accounts:giris"
LOGIN_REDIRECT_URL = "accounts:panel"
LOGOUT_REDIRECT_URL = "shop:anasayfa"

SESSION_COOKIE_AGE = 60 * 60 * 24 * 14  # 14 gün
SESSION_SAVE_EVERY_REQUEST = True

CART_SESSION_ID = 'cart'

CSRF_COOKIE_SECURE = os.getenv("CSRF_COOKIE_SECURE", "False") == "True"
SESSION_COOKIE_SECURE = os.getenv("SESSION_COOKIE_SECURE", "False") == "True"
SECURE_BROWSER_XSS_FILTER = True
SECURE_CONTENT_TYPE_NOSNIFF = True


JAZZMIN_SETTINGS = {
    # Başlık ve marka
    "site_title": "Lux Admin",
    "site_header": "Lux",
    "site_brand": "Lux.",
    "welcome_sign": "Hoş Geldiniz, Lux Yönetim Paneli",
    "copyright": "Lux © 2026",

    # Üst menüde arama
    "search_model": ["auth.User", "shop.Product"],

    # Üst navigasyon linkleri
    "topmenu_links": [
        {"name": "Ana Sayfa", "url": "/", "new_window": True},
        {"name": "Siteye Git", "url": "/", "new_window": True, "icon": "fas fa-home"},
        {"model": "auth.user"},
    ],

    # Sol menü ikonları
    "icons": {
        "auth":                     "fas fa-users-cog",
        "auth.user":                "fas fa-user",
        "auth.Group":               "fas fa-users",
        "shop.Product":             "fas fa-gamepad",
        "shop.Category":            "fas fa-tags",
        "shop.Review":              "fas fa-star",
        "orders.PaymentProof":      "fas fa-file-invoice-dollar",
    },

    # Varsayılan ikonlar
    "default_icon_parents": "fas fa-folder",
    "default_icon_children": "fas fa-circle",

    # Sol menü genişliği
    "sidebar_fixed": True,
    "navbar_fixed": True,
    "collapsed_sidebar": False,

    # Kullanıcı avatarı
    "show_ui_builder": False,

    # Sol menüde model sırası
    "order_with_respect_to": [
        "shop",
        "shop.Product",
        "shop.Category",
        "shop.Review",
        "orders",
        "orders.PaymentProof",
        "auth",
    ],

    # Özel linkler sol menüde
    "custom_links": {
        "shop": [{
            "name": "Siteyi Görüntüle",
            "url": "/",
            "icon": "fas fa-eye",
            "new_window": True,
        }]
    },
}

JAZZMIN_UI_TWEAKS = {
    "navbar_small_text": False,
    "footer_small_text": False,
    "body_small_text": False,
    "brand_small_text": False,

    # Renk teması — sitenize uygun koyu mavi
    "brand_colour": "navbar-dark",
    "accent": "accent-primary",
    "navbar": "navbar-dark navbar-primary",
    "no_navbar_border": True,
    "navbar_fixed": True,

    "layout_boxed": False,
    "footer_fixed": False,
    "sidebar_fixed": True,

    # Sidebar rengi
    "sidebar": "sidebar-dark-primary",
    "sidebar_nav_small_text": False,
    "sidebar_disable_expand": False,
    "sidebar_nav_child_indent": True,
    "sidebar_nav_compact_style": False,
    "sidebar_nav_legacy_style": False,
    "sidebar_nav_flat_style": False,

    # Tema
    "theme": "darkly",          # koyu mavi tema
    "dark_mode_theme": "darkly",

    # Buton stilleri
    "button_classes": {
        "primary":   "btn-primary",
        "secondary": "btn-secondary",
        "info":      "btn-info",
        "warning":   "btn-warning",
        "danger":    "btn-danger",
        "success":   "btn-success",
    },
}

# ======================
# E-posta (Şifre Sıfırlama)
# ======================
# Geliştirmede varsayılan olarak e-postaları konsola yazar.
EMAIL_BACKEND = os.getenv(
    "EMAIL_BACKEND",
    "django.core.mail.backends.console.EmailBackend"
    if DEBUG
    else "django.core.mail.backends.smtp.EmailBackend",
)

DEFAULT_FROM_EMAIL = os.getenv("DEFAULT_FROM_EMAIL", "no-reply@localhost")

EMAIL_HOST = os.getenv("EMAIL_HOST", "localhost")
EMAIL_PORT = int(os.getenv("EMAIL_PORT", "587"))
EMAIL_HOST_USER = os.getenv("EMAIL_HOST_USER", "")
EMAIL_HOST_PASSWORD = os.getenv("EMAIL_HOST_PASSWORD", "")
EMAIL_USE_TLS = os.getenv("EMAIL_USE_TLS", "True") == "True"
EMAIL_USE_SSL = os.getenv("EMAIL_USE_SSL", "False") == "True"

# Şifre sıfırlama linki geçerlilik süresi (saniye)
PASSWORD_RESET_TIMEOUT = int(os.getenv("PASSWORD_RESET_TIMEOUT", str(60 * 60 * 2)))  # 2 saat