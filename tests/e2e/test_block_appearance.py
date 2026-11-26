import pytest

from orion.appearance.models import AppearanceSettings
from orion.core.blocks import ContentStreamBlock
from orion.pages.models import ContentPage

pytestmark = [
    pytest.mark.e2e,
    pytest.mark.django_db(transaction=True, serialized_rollback=True),
]

APPEARANCE = {
    "background_color": "#0b1d2a",
    "title_size": 48,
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
            assert row["headingSize"] == 48, row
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


# A project's own style for a block: more specific than Orion's rules, loaded later.
PROJECT_CSS = """
html body main div[class^="block-"] :is(h1, h2, h3) {
  font-size: 10px; color: rgb(1, 2, 3);
}
html body main div[class^="block-"] > .orion-block { padding-block: 5px; }
html body main div[class^="block-"] p { color: rgb(1, 2, 3); }
"""


class TestAgainstProjectStyles:
    def test_the_editors_choice_wins_over_the_projects_style(
        self, live_server_page, home_page
    ):
        page = _publish(home_page, _blocks(with_appearance=True))
        live_server_page.goto(page.url)
        live_server_page.add_style_tag(content=PROJECT_CSS)

        rows = live_server_page.evaluate(SCRIPT)

        for row in rows:
            assert row["headingSize"] == 48, row
            assert row["headingColor"] == "rgb(255, 255, 255)", row
            assert row["padding"] == "96px", row
        text = next(row for row in rows if row["block"] == "block-text")
        assert text["textColor"] == "rgb(255, 255, 255)"

    def test_a_block_without_values_keeps_the_projects_style(
        self, live_server_page, home_page
    ):
        page = _publish(home_page, _blocks(with_appearance=False))
        live_server_page.goto(page.url)
        live_server_page.add_style_tag(content=PROJECT_CSS)

        rows = live_server_page.evaluate(SCRIPT)

        for row in rows:
            assert row["headingSize"] == 10, row
            assert row["padding"] == "5px", row


BUTTON_SCRIPT = """
() => {
  const button = document.querySelector('.block-hero .orion-button');
  // Colors of the button text, read once the 150 ms color transition has finished.
  return new Promise((resolve) => setTimeout(
    () => resolve(getComputedStyle(button).color), 400));
}
"""


class TestButtons:
    def _hero_with_button(self, extra):
        return [
            {
                "type": "hero",
                "value": {
                    "title": "<p>Portada</p>",
                    "buttons": [{"label": "Ver más", "url": "https://example.com/"}],
                    **extra,
                },
            }
        ]

    def test_a_text_color_does_not_reach_the_buttons(self, live_server_page, home_page):
        page = _publish(home_page, self._hero_with_button({"text_color": "#aa1313"}))
        live_server_page.goto(page.url)
        # A project that colors its button text with the site's ink variable.
        live_server_page.add_style_tag(
            content=".orion-button--primary { color: var(--color-ink); }"
        )

        color = live_server_page.evaluate(BUTTON_SCRIPT)
        title = live_server_page.evaluate(
            "getComputedStyle(document.querySelector('.block-hero h1')).color"
        )

        assert title == "rgb(170, 19, 19)"
        assert color == "rgb(31, 41, 51)"  # Orion's own ink, #1f2933


class TestTitleSize:
    SCRIPT = """
    () => ({
      size: parseFloat(getComputedStyle(document.querySelector('main h2')).fontSize),
      overflows: document.documentElement.scrollWidth > window.innerWidth,
    })
    """

    def _page(self, home_page, size):
        return _publish(
            home_page,
            [
                {
                    "type": "cards",
                    "value": {
                        "title": "<p>Servicios para toda la comunidad</p>",
                        "cards": [{"title": "Uno"}],
                        "title_size": size,
                    },
                }
            ],
        )

    def test_a_large_size_shrinks_on_a_phone_without_overflowing(
        self, live_server_page, home_page
    ):
        page = self._page(home_page, 100)
        live_server_page.set_viewport_size({"width": 375, "height": 800})
        live_server_page.goto(page.url)

        result = live_server_page.evaluate(self.SCRIPT)

        assert 32 <= result["size"] < 100, result
        assert not result["overflows"], result

    def test_a_small_size_is_kept_on_a_phone(self, live_server_page, home_page):
        page = self._page(home_page, 20)
        live_server_page.set_viewport_size({"width": 375, "height": 800})
        live_server_page.goto(page.url)

        assert live_server_page.evaluate(self.SCRIPT)["size"] == 20

    def test_it_grows_with_the_sites_text_size(self, live_server_page, home_page):
        appearance = AppearanceSettings.load()
        appearance.text_size = "large"
        appearance.save()
        page = self._page(home_page, 48)
        live_server_page.set_viewport_size({"width": 1280, "height": 800})
        live_server_page.goto(page.url)

        assert live_server_page.evaluate(self.SCRIPT)["size"] == 54


class TestTextSize:
    SCRIPT = """
    () => {
      const size = (selector) => {
        const node = document.querySelector(selector);
        return node ? parseFloat(getComputedStyle(node).fontSize) : null;
      };
      return {
        paragraph: size('.block-text .orion-richtext p'),
        item: size('.block-text .orion-richtext li'),
        heading: size('.block-text .orion-richtext h2'),
        eyebrow: size('.block-stats .orion-eyebrow'),
        title: size('.block-stats h2'),
        figure: size('.block-stats .orion-figure'),
        label: size('.block-stats .orion-figure + p'),
        button: size('.block-hero .orion-button'),
      };
    }
    """

    def _page(self, home_page, extra):
        return _publish(
            home_page,
            [
                {
                    "type": "hero",
                    "value": {
                        "title": "<p>Portada</p>",
                        "buttons": [
                            {"label": "Ver más", "url": "https://example.com/"}
                        ],
                        **extra,
                    },
                },
                {
                    "type": "text",
                    "value": {
                        "body": "<h2>Título</h2><p>Párrafo</p><ul><li>Uno</li></ul>",
                        **extra,
                    },
                },
                {
                    "type": "stats",
                    "value": {
                        "eyebrow": "Antetítulo",
                        "title": "<p>Cifras</p>",
                        "stats": [{"number": 10, "label": "Años"}],
                        **extra,
                    },
                },
            ],
        )

    def test_it_changes_the_reading_text_and_nothing_else(
        self, live_server_page, home_page
    ):
        page = self._page(home_page, {})
        live_server_page.goto(page.url)
        before = live_server_page.evaluate(self.SCRIPT)
        page.body = self._body_with_size(page, 22)
        page.save_revision().publish()
        live_server_page.goto(page.url)
        after = live_server_page.evaluate(self.SCRIPT)

        assert after["paragraph"] == after["item"] == after["label"] == 22, after
        for kept in ("heading", "title", "eyebrow", "figure", "button"):
            assert after[kept] == before[kept], (kept, before, after)

        # It wins over a project that sizes its own paragraphs.
        live_server_page.add_style_tag(
            content="html body main div p { font-size: 9px; }"
        )
        against = live_server_page.evaluate(self.SCRIPT)
        assert against["paragraph"] == against["label"] == 22, against

    def test_it_grows_with_the_sites_text_size(self, live_server_page, home_page):
        appearance = AppearanceSettings.load()
        appearance.text_size = "large"
        appearance.save()
        page = self._page(home_page, {"text_size": 16})
        live_server_page.goto(page.url)

        assert live_server_page.evaluate(self.SCRIPT)["paragraph"] == 18

    @staticmethod
    def _body_with_size(page, size):
        stream_block = ContentStreamBlock()
        raw = [
            {**block, "value": {**block["value"], "text_size": size}}
            for block in page.body.get_prep_value()
        ]
        return stream_block.clean(stream_block.to_python(raw))
