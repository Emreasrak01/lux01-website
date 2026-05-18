from typing import Any, Dict

from django.http import HttpRequest


def site_settings(request: HttpRequest) -> Dict[str, Any]:
    """Genel site ayarlarını template'lere ilet."""
    return {
        "SITE_ADI": "Lux",
        "SITE_TEMA": "dark",
    }
