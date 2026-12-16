from django import template

register = template.Library()


@register.filter
def truncate_words(value, number=5):
    words = str(value).split()

    if len(words) <= number:
        return value

    return " ".join(words[:number]) + "..."