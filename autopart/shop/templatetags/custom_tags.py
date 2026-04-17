from django import template
from shop.models import Product

register = template.Library()


@register.simple_tag
def site_name():
    return "AUTOPART"


@register.simple_tag(takes_context=True)
def user_email(context):
    return context['request'].user.email


@register.simple_tag
def latest_products():
    return Product.objects.order_by('-id')[:5]