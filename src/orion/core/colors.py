"""Color helpers shared by the settings and the blocks."""

import re

HEX_COLOR = re.compile(r"^#[0-9a-fA-F]{6}$")

# Orion's default text color: the one used when a background asks for dark text.
DARK_INK = "#1f2933"
LIGHT_INK = "#ffffff"


def _luminance(hex_color):
    def linear(channel):
        if channel <= 0.04045:
            return channel / 12.92
        return ((channel + 0.055) / 1.055) ** 2.4

    red, green, blue = (
        linear(int(hex_color[index : index + 2], 16) / 255) for index in (1, 3, 5)
    )
    return 0.2126 * red + 0.7152 * green + 0.0722 * blue


def contrast_ratio(first, second):
    """WCAG contrast ratio between two ``#rrggbb`` colors."""
    lighter, darker = sorted((_luminance(first), _luminance(second)), reverse=True)
    return (lighter + 0.05) / (darker + 0.05)


def readable_ink(background):
    """The text color, dark or light, that reads better on a ``#rrggbb`` background."""
    if contrast_ratio(background, LIGHT_INK) >= contrast_ratio(background, DARK_INK):
        return LIGHT_INK
    return DARK_INK
