"""Write the appearance setting as CSS variables.

Only validated values reach the CSS: colors that match the hexadecimal pattern and
options from the fixed lists below. Anything else is ignored.
"""

from orion.appearance.tones import accent_pair, primary_scale
from orion.core.colors import HEX_COLOR

SYSTEM_SANS = 'ui-sans-serif, system-ui, -apple-system, "Segoe UI", Roboto, sans-serif'

# The font files are declared in orion.css; the browser downloads only the ones used.
FONT_PAIRINGS = {
    "modern": {
        "sans": f'"Orion Figtree", {SYSTEM_SANS}',
        "display": f'"Orion Figtree", {SYSTEM_SANS}',
        "preload": ["orion/fonts/figtree-latin.woff2"],
    },
    "classic": {
        "sans": f'"Orion Figtree", {SYSTEM_SANS}',
        "display": '"Orion Young Serif", Georgia, "Times New Roman", serif',
        "preload": [
            "orion/fonts/figtree-latin.woff2",
            "orion/fonts/young-serif-400-latin.woff2",
        ],
    },
    "legible": {
        "sans": f'"Orion Atkinson Hyperlegible", {SYSTEM_SANS}',
        "display": f'"Orion Atkinson Hyperlegible", {SYSTEM_SANS}',
        "preload": ["orion/fonts/atkinson-hyperlegible-next-400-latin.woff2"],
    },
}

TEXT_SIZES = {"small": "93.75%", "medium": "100%", "large": "112.5%"}

# The radius scale of the utilities Orion's templates use, per choice (in rem).
RADIUS_SCALE = ("xs", "sm", "md", "lg", "xl", "2xl", "3xl", "4xl")
CORNERS = {
    "square": dict.fromkeys(RADIUS_SCALE, 0),
    "soft": dict(
        zip(RADIUS_SCALE, (0.125, 0.25, 0.375, 0.5, 0.75, 1, 1.5, 2), strict=True)
    ),
    "round": dict(
        zip(RADIUS_SCALE, (0.25, 0.5, 0.75, 1, 1.25, 1.75, 2.25, 3), strict=True)
    ),
}


def _is_color(value):
    return isinstance(value, str) and HEX_COLOR.match(value) is not None


def selected_preloads(appearance):
    """Static paths of the font files to preload for the chosen pairing."""
    pairing = FONT_PAIRINGS.get(appearance.font_pairing)
    return pairing["preload"] if pairing else []


def build_css(appearance):
    """The CSS of an appearance setting; empty when it changes nothing."""
    variables = {}
    if _is_color(appearance.primary_color):
        for tone, color in primary_scale(appearance.primary_color).items():
            variables[f"--color-primary-{tone}"] = color
    if _is_color(appearance.accent_color):
        for tone, color in accent_pair(appearance.accent_color).items():
            variables[f"--color-accent-{tone}"] = color
    pairing = FONT_PAIRINGS.get(appearance.font_pairing)
    if pairing:
        variables["--font-sans"] = pairing["sans"]
        variables["--font-display"] = pairing["display"]
    corners = CORNERS.get(appearance.corners)
    if corners:
        for name, radius in corners.items():
            variables[f"--radius-{name}"] = f"{radius}rem"

    rules = []
    if variables:
        declarations = ";".join(f"{name}:{value}" for name, value in variables.items())
        rules.append(f":root{{{declarations}}}")
    if appearance.text_size in TEXT_SIZES:
        rules.append(f"html{{font-size:{TEXT_SIZES[appearance.text_size]}}}")
    return "".join(rules)
