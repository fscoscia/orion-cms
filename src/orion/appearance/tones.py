"""Turn the colors an administrator picks into the tones the design uses."""

import colorsys

# Lightness of the light tones of the primary scale. The chosen color is the 600 tone:
# the others keep its hue and saturation.
LIGHT_TONES = {50: 0.96, 100: 0.91, 200: 0.82, 300: 0.70, 400: 0.58}
# How much of the chosen color's lightness each dark tone keeps.
DARK_TONES = {700: 0.82, 800: 0.66, 900: 0.54}
DARKEST = 0.08


def _to_hls(hex_color):
    channels = (int(hex_color[index : index + 2], 16) / 255 for index in (1, 3, 5))
    return colorsys.rgb_to_hls(*channels)


def _to_hex(hue, lightness, saturation):
    red, green, blue = colorsys.hls_to_rgb(hue, lightness, saturation)
    return f"#{round(red * 255):02x}{round(green * 255):02x}{round(blue * 255):02x}"


def primary_scale(hex_color):
    """The ``--color-primary-*`` tones for a chosen color, as ``{tone: hex}``.

    The tones always go from the lightest to the darkest, whatever was chosen.
    """
    hue, base, saturation = _to_hls(hex_color)
    targets = dict(LIGHT_TONES)
    targets[500] = (targets[400] + base) / 2
    targets[600] = base
    for tone, kept in DARK_TONES.items():
        targets[tone] = max(base * kept, DARKEST)

    scale = {}
    previous = 1.0
    for tone in sorted(targets):
        previous = min(targets[tone], previous)
        scale[tone] = _to_hex(hue, previous, saturation)
    scale[600] = hex_color.lower()
    return scale


def accent_pair(hex_color):
    """The ``--color-accent-500`` and ``600`` tones for a chosen color."""
    hue, lightness, saturation = _to_hls(hex_color)
    darker = _to_hex(hue, max(lightness * 0.88, DARKEST), saturation)
    return {500: hex_color.lower(), 600: darker}
