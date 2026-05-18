from typing import Any, Dict

from django.http import HttpRequest


from .cart import Cart

def cart(request: HttpRequest) -> Dict[str, Any]:
    """Her template'te sepet bilgilerini sağla."""
    cart_obj = Cart(request)
    return {
        "cart": cart_obj,
        "sepet_urun_sayisi": len(cart_obj),
    }






