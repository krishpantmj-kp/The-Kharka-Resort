"""
Django settings for The Kharka Resort project.
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent

# Load environment variables from .env file
load_dotenv(BASE_DIR / ".env")

# Quick-start development settings - unsuitable for production
# See https://docs.djangoproject.com/en/5.1/howto/deployment/checklist/

SECRET_KEY = os.getenv("SECRET_KEY", "django-insecure-the-kharka-resort-default-key-change-in-prod")

DEBUG = os.getenv("DEBUG", "True").lower() in ("true", "1", "yes")

ALLOWED_HOSTS = ["*"]

CSRF_TRUSTED_ORIGINS = [
    origin.strip()
    for origin in os.getenv(
        "CSRF_TRUSTED_ORIGINS",
        "http://localhost:8000,http://127.0.0.1:8000,https://*.ngrok-free.app,https://*.ngrok.io,https://*.ngrok.app,https://*.ngrok-free.dev"
    ).split(",")
    if origin.strip()
]
CSRF_TRUSTED_ORIGINS.extend([
    "http://localhost:8001",
    "http://127.0.0.1:8001",
    "https://*.ngrok-free.app",
    "https://*.ngrok-free.dev",
    "https://*.ngrok.io",
    "https://*.ngrok.app",
    "https://*.vercel.app",
])

SITE_URL = os.getenv("SITE_URL", "http://localhost:8000")

# Application definition
INSTALLED_APPS = [
    # Django Unfold Admin Theme (Must be before django.contrib.admin)
    "unfold",
    "unfold.contrib.filters",
    "unfold.contrib.forms",
    "unfold.contrib.inlines",
    "unfold.contrib.import_export",
    "unfold.contrib.guardian",
    "unfold.contrib.simple_history",
    
    # Core Django apps
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "django.contrib.sitemaps",

    # Custom Resort Apps
    "apps.core.apps.CoreConfig",
    "apps.accommodations.apps.AccommodationsConfig",
    "apps.dining.apps.DiningConfig",
    "apps.facilities.apps.FacilitiesConfig",
    "apps.bookings.apps.BookingsConfig",
    "apps.notifications.apps.NotificationsConfig",
    "apps.assistant.apps.AssistantConfig",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "whitenoise.middleware.WhiteNoiseMiddleware",  # Whitenoise for robust static serving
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
                # Global context processor for Resort Profile & VAPID info
                "apps.core.context_processors.resort_global_context",
            ],
        },
    },
]

WSGI_APPLICATION = "config.wsgi.application"

# Database configuration
# https://docs.djangoproject.com/en/5.1/ref/settings/#databases

DATABASE_URL = os.getenv("DATABASE_URL", "")

if DATABASE_URL:
    import urllib.parse
    parsed = urllib.parse.urlparse(DATABASE_URL)
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.postgresql",
            "NAME": parsed.path[1:],
            "USER": parsed.username,
            "PASSWORD": parsed.password,
            "HOST": parsed.hostname,
            "PORT": parsed.port or "5432",
        }
    }
elif os.getenv("DB_NAME") and os.getenv("DB_USER"):
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.postgresql",
            "NAME": os.getenv("DB_NAME"),
            "USER": os.getenv("DB_USER"),
            "PASSWORD": os.getenv("DB_PASSWORD", ""),
            "HOST": os.getenv("DB_HOST", "localhost"),
            "PORT": os.getenv("DB_PORT", "5432"),
        }
    }
else:
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.sqlite3",
            "NAME": BASE_DIR / "db.sqlite3",
        }
    }

# Password validation
# https://docs.djangoproject.com/en/5.1/ref/settings/#auth-password-validators

AUTH_PASSWORD_VALIDATORS = [
    {
        "NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.MinimumLengthValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.CommonPasswordValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.NumericPasswordValidator",
    },
]

# Internationalization
# https://docs.djangoproject.com/en/5.1/topics/i18n/

LANGUAGE_CODE = "en-us"

TIME_ZONE = "Asia/Kathmandu"

USE_I18N = True

USE_TZ = True

# Static files (CSS, JavaScript, Images)
# https://docs.djangoproject.com/en/5.1/howto/static-files/

STATIC_URL = "/static/"
STATICFILES_DIRS = [BASE_DIR / "static"]
STATIC_ROOT = BASE_DIR / "staticfiles"

# Whitenoise storage with caching and compression
STATICFILES_STORAGE = "whitenoise.storage.CompressedManifestStaticFilesStorage"

# Media files (Uploaded by CMS)
MEDIA_URL = "/media/"
MEDIA_ROOT = BASE_DIR / "media"

# Default primary key field type
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# VAPID Web Push Configuration
VAPID_PUBLIC_KEY = os.getenv("VAPID_PUBLIC_KEY", "")
VAPID_PRIVATE_KEY = os.getenv("VAPID_PRIVATE_KEY", "").replace("\\n", "\n")
VAPID_ADMIN_EMAIL = os.getenv("VAPID_ADMIN_EMAIL", "info@kharkaresort.com")

# Email settings
EMAIL_BACKEND = os.getenv("EMAIL_BACKEND", "django.core.mail.backends.console.EmailBackend")
EMAIL_HOST = os.getenv("EMAIL_HOST", "")
EMAIL_PORT = int(os.getenv("EMAIL_PORT", 587))
EMAIL_HOST_USER = os.getenv("EMAIL_HOST_USER", "")
EMAIL_HOST_PASSWORD = os.getenv("EMAIL_HOST_PASSWORD", "")
EMAIL_USE_TLS = os.getenv("EMAIL_USE_TLS", "True").lower() in ("true", "1")
DEFAULT_FROM_EMAIL = os.getenv("DEFAULT_FROM_EMAIL", "The Kharka Resort <info@kharkaresort.com>")

# Security Settings for Production
if not DEBUG:
    SECURE_SSL_REDIRECT = True
    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True
    SECURE_BROWSER_XSS_FILTER = True
    SECURE_CONTENT_TYPE_NOSNIFF = True
    X_FRAME_OPTIONS = "DENY"
    SECURE_HSTS_SECONDS = 31536000
    SECURE_HSTS_INCLUDE_SUBDOMAINS = True
    SECURE_HSTS_PRELOAD = True

# Django Unfold Configuration
UNFOLD = {
    "SITE_TITLE": "The Kharka Resort CMS",
    "SITE_HEADER": "The Kharka Resort Administration",
    "SITE_URL": "/",
    "SITE_SYMBOL": "spa",  # Material Symbols icon
    "DASHBOARD_CALLBACK": "apps.core.admin_dashboard.dashboard_callback",
    "COLORS": {
        "primary": {
            "50": "240 248 243",
            "100": "218 238 226",
            "200": "184 222 199",
            "300": "141 199 164",
            "400": "94 170 125",
            "500": "59 140 94",
            "600": "43 113 74",
            "700": "36 89 60",
            "800": "30 71 49",
            "900": "26 59 42",
            "950": "13 33 23",
        },
    },
    "SIDEBAR": {
        "show_search": True,
        "show_all_applications": True,
        "navigation": [
            {
                "title": "Executive Overview",
                "separator": False,
                "items": [
                    {
                        "title": "Dashboard Home",
                        "icon": "dashboard",
                        "link": "/admin/",
                    },
                    {
                        "title": "Resort Profile & Contact",
                        "icon": "home_work",
                        "link": "/admin/core/resortprofile/",
                    },
                ],
            },
            {
                "title": "Dining & Hospitality",
                "separator": True,
                "items": [
                    {
                        "title": "Menu Dishes & Prices",
                        "icon": "restaurant_menu",
                        "link": "/admin/dining/menuitem/",
                    },
                    {
                        "title": "Menu Categories",
                        "icon": "category",
                        "link": "/admin/dining/menucategory/",
                    },
                    {
                        "title": "Facilities & Construction",
                        "icon": "deck",
                        "link": "/admin/facilities/facility/",
                    },
                ],
            },
            {
                "title": "Customer Interactions",
                "separator": True,
                "items": [
                    {
                        "title": "Bookings & Inquiries",
                        "icon": "rate_review",
                        "link": "/admin/bookings/inquiry/",
                        "badge": "apps.core.admin_dashboard.pending_inquiries_badge",
                    },
                    {
                        "title": "Web Push Notifications",
                        "icon": "notifications_active",
                        "link": "/admin/notifications/pushnotification/",
                    },
                    {
                        "title": "Push Subscribers",
                        "icon": "devices",
                        "link": "/admin/notifications/pushsubscription/",
                    },
                    {
                        "title": "Assistant Knowledge Base",
                        "icon": "smart_toy",
                        "link": "/admin/assistant/knowledgeitem/",
                    },
                ],
            },
            {
                "title": "Media & Marketing",
                "separator": True,
                "items": [
                    {
                        "title": "TikTok Videos Showcase",
                        "icon": "smart_display",
                        "link": "/admin/core/herovideo/",
                    },
                    {
                        "title": "Special Offers & Packages",
                        "icon": "local_offer",
                        "link": "/admin/core/specialoffer/",
                    },
                    {
                        "title": "Resort Photo Gallery",
                        "icon": "photo_library",
                        "link": "/admin/core/galleryitem/",
                    },
                    {
                        "title": "Guest Testimonials",
                        "icon": "reviews",
                        "link": "/admin/core/testimonial/",
                    },
                    {
                        "title": "Frequently Asked Questions",
                        "icon": "help",
                        "link": "/admin/core/faq/",
                    },
                ],
            },
        ],
    },
}
