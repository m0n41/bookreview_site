from django import template
from datetime import datetime
from django.core.cache import cache
from django.template.loader import render_to_string

register = template.Library()

@register.simple_tag
def rating_stars(value):
    if value is None:
        return ""
    
    int_value = int(value)
    stars = ""
    
    for i in range(5):
        if i < int_value:
            stars += "★"
        else:
            stars += "☆"
    
    return stars