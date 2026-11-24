from django.contrib import messages
from django.core.exceptions import PermissionDenied
from django.shortcuts import redirect
from django.urls import reverse
from django.utils.translation import gettext as _
from django.views.decorators.http import require_POST
from wagtail.log_actions import log

from orion.appearance.models import AppearanceSettings
from orion.editor.roles import is_site_administrator

RESET_ACTION = "orion.appearance.reset"
FIELDS = ("primary_color", "accent_color", "font_pairing", "text_size", "corners")


@require_POST
def reset(request):
    """Erase every value, so the site looks as Orion and the project designed it."""
    user = request.user
    if not (
        user.is_authenticated
        and is_site_administrator(user)
        and user.has_perm("orion_appearance.change_appearancesettings")
    ):
        raise PermissionDenied
    appearance = AppearanceSettings.load()
    for name in FIELDS:
        setattr(appearance, name, "")
    appearance.save()
    log(appearance, RESET_ACTION, user=user)
    messages.success(request, _("The appearance was reset."))
    return redirect(
        reverse(
            "wagtailsettings:edit",
            args=["orion_appearance", "appearancesettings", appearance.pk],
        )
    )
