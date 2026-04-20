from django import template
from shop.models import Category
from django.utils import timezone

register = template.Library()

@register.simple_tag
def current_time_tag():
    return timezone.now().strftime("%d.%m.%Y %H:%M")


@register.simple_tag(takes_context=True)
def welcome_user(context):
    request = context['request']
    if request.user.is_authenticated:
        return f"Рады видеть вас, {request.user.username}!"
    return "Добро пожаловать в AUTOPART!"


@register.simple_tag
def get_sidebar_categories():
    return Category.objects.all()