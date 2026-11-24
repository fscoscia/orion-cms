from django.core.validators import RegexValidator
from django.db import models
from django.utils.translation import gettext_lazy as _
from wagtail.admin.panels import FieldPanel, HelpPanel, MultiFieldPanel
from wagtail.contrib.settings.models import BaseGenericSetting, register_setting

from orion.core.colors import HEX_COLOR
from orion.core.forms import ColorWidget

color_validator = RegexValidator(
    HEX_COLOR, _("Enter a color like #1f9a8e."), code="invalid_color"
)


class FontPairing(models.TextChoices):
    MODERN = "modern", _("Modern (Figtree)")
    CLASSIC = "classic", _("Classic (Young Serif and Figtree)")
    LEGIBLE = "legible", _("Easy to read (Atkinson Hyperlegible)")


class TextSize(models.TextChoices):
    SMALL = "small", _("Small")
    MEDIUM = "medium", _("Medium")
    LARGE = "large", _("Large")


class Corners(models.TextChoices):
    SQUARE = "square", _("Square")
    SOFT = "soft", _("Soft")
    ROUND = "round", _("Round")


@register_setting(icon="view")
class AppearanceSettings(BaseGenericSetting):
    """How the site looks: colors, typography, text size and corners.

    Every field is optional. A site with no values looks as Orion and the project
    designed it.
    """

    primary_color = models.CharField(
        _("main color"),
        max_length=7,
        blank=True,
        validators=[color_validator],
        help_text=_("Buttons, links and highlights. Empty keeps the site's own color."),
    )
    accent_color = models.CharField(
        _("accent color"),
        max_length=7,
        blank=True,
        validators=[color_validator],
        help_text=_("Used sparingly, for emphasis. Empty keeps the site's own color."),
    )
    font_pairing = models.CharField(
        _("typography"),
        max_length=10,
        blank=True,
        choices=FontPairing.choices,
        help_text=_("Empty keeps the site's own fonts."),
    )
    text_size = models.CharField(
        _("text size"),
        max_length=10,
        blank=True,
        choices=TextSize.choices,
        help_text=_("Empty keeps the site's own size."),
    )
    corners = models.CharField(
        _("corners"),
        max_length=10,
        blank=True,
        choices=Corners.choices,
        help_text=_("Empty keeps the site's own corners."),
    )

    panels = [
        MultiFieldPanel(
            [
                FieldPanel("primary_color", widget=ColorWidget(contrast=True)),
                FieldPanel("accent_color", widget=ColorWidget()),
            ],
            heading=_("Colors"),
        ),
        MultiFieldPanel(
            [
                FieldPanel("font_pairing"),
                FieldPanel("text_size"),
                FieldPanel("corners"),
            ],
            heading=_("Typography and shape"),
        ),
        HelpPanel(
            template="orion_appearance/reset_button.html", heading=_("Start over")
        ),
    ]

    class Meta:
        verbose_name = _("appearance")
        verbose_name_plural = _("appearance")

    @property
    def is_empty(self):
        return not any(
            (
                self.primary_color,
                self.accent_color,
                self.font_pairing,
                self.text_size,
                self.corners,
            )
        )
