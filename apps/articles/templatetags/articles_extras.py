import re

from django import template
from django.utils.safestring import mark_safe

register = template.Library()

HIGHLIGHT_PATTERN = re.compile(r'\[\[(.+?)\]\]')


@register.filter
def highlight_terms(value):
    if not value:
        return ''

    def replace(match):
        term = match.group(1)
        return (
            '<span class="article-highlight">'
            f'{term} <span class="article-highlight-icon">&#128269;</span>'
            '</span>'
        )

    highlighted = HIGHLIGHT_PATTERN.sub(replace, value)

    if not any(tag in highlighted.lower() for tag in ('<p', '<div', '<br', '<ul', '<ol', '<li', '<h1', '<h2', '<h3', '<blockquote')):
        highlighted = highlighted.replace('\r\n', '\n').replace('\n', '<br>')

    return mark_safe(highlighted)
