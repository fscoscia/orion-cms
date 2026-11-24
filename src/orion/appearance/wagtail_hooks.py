from django.urls import path
from django.utils.translation import gettext_lazy as _
from wagtail import hooks

from orion.appearance import views


@hooks.register("register_admin_urls")
def register_appearance_urls():
    return [path("orion/appearance/reset/", views.reset, name="orion_appearance_reset")]


@hooks.register("register_log_actions")
def register_appearance_log_actions(actions):
    actions.register_action(
        views.RESET_ACTION, _("Reset the appearance"), _("Reset the appearance")
    )
