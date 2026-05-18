from django import template

from shop.image_utils import get_thumbnail_url


register = template.Library()


@register.filter
def thumbnail_url(image_field, size: str) -> str:
    return get_thumbnail_url(image_field, size)
