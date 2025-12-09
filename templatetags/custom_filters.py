from django import template
from django.template.defaultfilters import floatformat

register = template.Library()

@register.filter(name='custom_intcomma')
def custom_intcomma(value, decimal_pos=2):
    formatted_value = floatformat(value, decimal_pos)
    parts = formatted_value.split('.')
    parts[0] = "{:,}".format(int(parts[0]))
    return ".".join(parts)