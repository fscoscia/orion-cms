import pytest

from orion.core.blocks import ContentStreamBlock
from orion.pages.models import ContentPage

pytestmark = [
    pytest.mark.e2e,
    pytest.mark.django_db(transaction=True, serialized_rollback=True),
]

APPEARANCE = {
    "background_color": "#0b1d2a",
    "title_size": "large",
    "spacing": "wide",
}


def _publish(home_page, raw):
    stream_block = ContentStreamBlock()
    body = stream_block.clean(stream_block.to_python(raw))
    page = home_page.add_child(
        instance=ContentPage(title="Con apariencia", slug="con-apariencia", body=body)
    )
    page.save_revision().publish()
    return page


def _blocks(with_appearance):
    extra = APPEARANCE if with_appearance else {}
    return [
        {"type": "hero", "value": {"title": "<p>Portada</p>", **extra}},
        {
            "type": "text",
            "value": {"body": "<h2>Un título</h2><p>Un párrafo.</p>", **extra},
        },
        {
            "type": "cards",
            "value": {
                "title": "<p>Servicios</p>",
                "cards": [{"title": "Uno"}],
                **extra,
            },
        },
        {
            "type": "stats",
            "value": {
                "title": "<p>Cifras</p>",
                "stats": [{"number": 10, "label": "Años"}],
                **extra,
            },
        },
    ]


SCRIPT = """
() => [...document.querySelectorAll('main > div[class^="block-"]')].map((wrapper) => {
  const section = wrapper.querySelector(':scope > .orion-block');
  const heading = wrapper.querySelector('h1, h2, h3');
  const text = wrapper.querySelector('p');
  return {
    block: wrapper.className,
    wrapperBg: getComputedStyle(wrapper).backgroundColor,
    sectionBg: section ? getComputedStyle(section).backgroundColor : null,
    padding: section ? getComputedStyle(section).paddingTop : null,
    headingSize: heading ? parseFloat(getComputedStyle(heading).fontSize) : null,
    headingColor: heading ? getComputedStyle(heading).color : null,
    textColor: text ? getComputedStyle(text).color : null,
  };
})
"""


class TestBlockAppearance:
    def test_the_chosen_values_show_in_every_block(self, live_server_page, home_page):
        errors = []
        live_server_page.on(
            "console",
            lambda message: (
                errors.append(message.text) if message.type == "error" else None
            ),
        )
        page = _publish(home_page, _blocks(with_appearance=True))

        live_server_page.goto(page.url)
        rows = live_server_page.evaluate(SCRIPT)

        assert [row["block"] for row in rows] == [
            "block-hero",
            "block-text",
            "block-cards",
            "block-stats",
        ]
        for row in rows:
            assert row["wrapperBg"] == "rgb(11, 29, 42)", row
            # A section that paints itself lets the chosen color show.
            assert row["sectionBg"] == "rgba(0, 0, 0, 0)", row
            assert row["padding"] == "96px", row
            assert row["headingSize"] >= 36, row
            assert row["headingColor"] == "rgb(255, 255, 255)", row
        # The text color was picked to read on the dark background.
        text = next(row for row in rows if row["block"] == "block-text")
        assert text["textColor"] == "rgb(255, 255, 255)"
        assert not [e for e in errors if "Content Security Policy" in e], errors

    def test_without_values_nothing_changes(self, live_server_page, home_page):
        page = _publish(home_page, _blocks(with_appearance=False))

        live_server_page.goto(page.url)
        rows = live_server_page.evaluate(SCRIPT)

        for row in rows:
            assert row["wrapperBg"] == "rgba(0, 0, 0, 0)", row
        assert not live_server_page.locator("[data-bg], [data-ink]").count()
