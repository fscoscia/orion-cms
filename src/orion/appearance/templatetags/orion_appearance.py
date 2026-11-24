from django import template
from django.templatetags.static import static
from django.utils.html import format_html, format_html_join

from orion.appearance.css import build_css, selected_preloads
from orion.appearance.models import AppearanceSettings

register = template.Library()


def _appearance(context):
    request = context.get("request")
    return AppearanceSettings.load(request_or_site=request)


@register.simple_tag(takes_context=True)
def appearance_preloads(context):
    """Preload the font files of the chosen typography, for <head>."""
    return format_html_join(
        "",
        '<link rel="preload" href="{}" as="font" type="font/woff2" crossorigin>',
        ((static(path),) for path in selected_preloads(_appearance(context))),
    )


@register.simple_tag(takes_context=True)
def appearance_style(context):
    """The appearance as one <style> for <head>; nothing when it changes nothing."""
    css = build_css(_appearance(context))
    if not css:
        return ""
    request = context.get("request")
    nonce = getattr(request, "csp_nonce", "")
    return format_html('<style nonce="{}">{}</style>', nonce, css)
