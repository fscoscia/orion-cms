from django.apps import AppConfig
from django.utils.translation import gettext_lazy as _


class AppearanceConfig(AppConfig):
    name = "orion.appearance"
    label = "orion_appearance"
    verbose_name = _("Appearance")
    default_auto_field = "django.db.models.BigAutoField"
