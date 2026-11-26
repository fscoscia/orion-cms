from datetime import timedelta

import pytest
from django.urls import reverse
from django.utils import timezone

from orion.core.blocks import ContentStreamBlock
from orion.editor.models import PreviewLink
from orion.pages.models import ContentPage

pytestmark = [
    pytest.mark.e2e,
    pytest.mark.django_db(transaction=True, serialized_rollback=True),
]

PANEL = ".orion-panel"
# While it refreshes, Wagtail loads a second frame; this id is the one being shown.
PREVIEW = "#w-preview-iframe"


@pytest.fixture
def page_with_blocks(home_page):
    stream_block = ContentStreamBlock()
    raw = [
        {
            "type": "hero",
            "value": {
                "title": "<p>Portada</p>",
                "buttons": [{"label": "Ver más", "url": "https://example.com/"}],
            },
        },
        {
            "type": "text",
            "value": {"body": "<p>Un párrafo.</p>", "background_color": "#112233"},
        },
    ]
    body = stream_block.clean(stream_block.to_python(raw))
    page = home_page.add_child(
        instance=ContentPage(title="Panel", slug="panel", body=body)
    )
    page.save_revision().publish()
    return ContentPage.objects.get(pk=page.pk)


@pytest.fixture
def editor(live_server_page, admin_user, page_with_blocks):
    """The page editor on a wide screen, with its preview open."""
    page = live_server_page
    page.set_viewport_size({"width": 1500, "height": 900})
    page.goto(reverse("wagtailadmin_login"))
    page.fill("#id_username", admin_user.get_username())
    page.fill("#id_password", "password")
    page.click("button[type=submit]")
    page.wait_for_url("**/admin/")
    page.goto(reverse("wagtailadmin_pages:edit", args=[page_with_blocks.pk]))
    page.frame_locator(PREVIEW).locator("[data-block-id]").first.wait_for()
    # Wagtail takes the form's starting state two seconds after loading: a change made
    # before that counts as part of it, and nothing would refresh the preview.
    page.wait_for_timeout(2600)
    return page


def _block(editor, page, index):
    frame = editor.frame_locator(PREVIEW)
    return frame.locator(f'[data-block-id="{page.body[index].id}"]')


def _field(editor, index, name):
    return editor.locator(f'[name="body-{index}-value-{name}"]')


def _wait_until(editor, condition, message):
    for _attempt in range(50):
        if condition():
            return
        editor.wait_for_timeout(200)
    raise AssertionError(message)


def _published_values(page, index):
    return ContentPage.objects.get(pk=page.pk).body[index].value


def _latest_values(page, index):
    page = ContentPage.objects.get(pk=page.pk)
    revision = page.get_latest_revision_as_object()
    return revision.body[index].value


class TestPreviewPanel:
    def test_a_click_opens_the_panel_with_the_blocks_values(
        self, editor, page_with_blocks
    ):
        _block(editor, page_with_blocks, 1).click()

        panel = editor.locator(PANEL)
        panel.wait_for()
        assert panel.locator("#orion-panel-background-color").input_value() == "#112233"
        assert panel.locator("#orion-panel-title-size").input_value() == ""
        assert "2px" in _block(editor, page_with_blocks, 1).evaluate(
            "(el) => el.style.outline"
        )

    def test_another_block_takes_the_panel(self, editor, page_with_blocks):
        _block(editor, page_with_blocks, 1).click()
        editor.locator(PANEL).wait_for()

        _block(editor, page_with_blocks, 0).click()

        _wait_until(
            editor,
            lambda: editor.locator("#orion-panel-background-color").input_value() == "",
            "the panel did not move to the other block",
        )
        assert editor.locator(PANEL).count() == 1

    def test_a_change_reaches_the_form_the_preview_and_the_draft_not_the_site(
        self, editor, page_with_blocks
    ):
        _block(editor, page_with_blocks, 1).click()
        editor.locator("#orion-panel-background-color").fill("#445566")
        editor.locator("#orion-panel-title-size").fill("40")

        assert _field(editor, 1, "background_color").input_value() == "#445566"
        assert _field(editor, 1, "title_size").input_value() == "40"
        _wait_until(
            editor,
            lambda: (
                "#445566"
                in (_block(editor, page_with_blocks, 1).get_attribute("style") or "")
            ),
            "the preview did not show the new color",
        )
        # The panel stays, on the same block, after the preview was drawn again.
        assert editor.locator(PANEL).is_visible()
        _wait_until(
            editor,
            lambda: (
                "2px"
                in _block(editor, page_with_blocks, 1).evaluate(
                    "(el) => el.style.outline"
                )
            ),
            "the block was not outlined again",
        )
        # The panel publishes nothing: the draft follows the form, as with any edit
        # (the editor autosaves), and the published page keeps its values.
        assert _published_values(page_with_blocks, 1)["background_color"] == "#112233"

        editor.click("footer.footer button.action-save")
        editor.wait_for_load_state("networkidle")
        _wait_until(
            editor,
            lambda: (
                _latest_values(page_with_blocks, 1)["background_color"] == "#445566"
            ),
            "the saved revision does not have the new color",
        )
        assert _latest_values(page_with_blocks, 1)["title_size"] == 40
        assert _published_values(page_with_blocks, 1)["background_color"] == "#112233"

    def test_picking_a_color_writes_it_too(self, editor, page_with_blocks):
        _block(editor, page_with_blocks, 1).click()

        editor.locator(f"{PANEL} input[type=color]").nth(1).evaluate(
            "(el) => { el.value = '#ff8800'; "
            "el.dispatchEvent(new Event('input', {bubbles: true})); }"
        )

        assert _field(editor, 1, "text_color").input_value() == "#ff8800"

    def test_the_text_size_is_set_from_the_panel(self, editor, page_with_blocks):
        _block(editor, page_with_blocks, 1).click()

        editor.locator("#orion-panel-text-size").fill("22")

        assert _field(editor, 1, "text_size").input_value() == "22"
        _wait_until(
            editor,
            lambda: (
                _block(editor, page_with_blocks, 1)
                .locator("p")
                .evaluate("(el) => getComputedStyle(el).fontSize")
                == "22px"
            ),
            "the preview did not show the text size",
        )

        editor.locator(f"{PANEL} button.button").click()

        assert _field(editor, 1, "text_size").input_value() == ""

    def test_the_panel_clears_the_appearance(self, editor, page_with_blocks):
        _block(editor, page_with_blocks, 1).click()

        editor.locator(f"{PANEL} button.button").click()

        assert _field(editor, 1, "background_color").input_value() == ""
        assert editor.locator("#orion-panel-background-color").input_value() == ""

    def test_the_form_changes_show_in_the_panel(self, editor, page_with_blocks):
        _block(editor, page_with_blocks, 1).click()
        editor.locator(PANEL).wait_for()

        # The field sits in the block's collapsed settings: change it as typing would.
        _field(editor, 1, "background_color").evaluate(
            "(el) => { el.value = '#778899'; "
            "el.dispatchEvent(new Event('input', {bubbles: true})); }"
        )

        _wait_until(
            editor,
            lambda: (
                editor.locator("#orion-panel-background-color").input_value()
                == "#778899"
            ),
            "the panel did not follow the form",
        )

    def test_escape_closes_it_and_removes_the_outline(self, editor, page_with_blocks):
        _block(editor, page_with_blocks, 1).click()
        editor.locator("#orion-panel-background-color").focus()

        editor.keyboard.press("Escape")

        assert editor.locator(PANEL).count() == 0
        _wait_until(
            editor,
            lambda: (
                _block(editor, page_with_blocks, 1).evaluate("(el) => el.style.outline")
                == ""
            ),
            "the outline stayed",
        )

    def test_a_link_in_a_block_opens_the_panel_without_navigating(
        self, editor, page_with_blocks
    ):
        frame = editor.frame_locator(PREVIEW)

        frame.locator("a.orion-button").click()

        editor.locator(PANEL).wait_for()
        assert frame.locator("[data-block-id]").count() == 2

    def test_a_removed_block_closes_the_panel(self, editor, page_with_blocks):
        _block(editor, page_with_blocks, 1).click()
        editor.locator(PANEL).wait_for()
        block = editor.locator(f'[data-contentpath="{page_with_blocks.body[1].id}"]')

        block.locator('button[data-streamfield-action="DELETE"]').first.click()

        editor.locator(PANEL).wait_for(state="detached")

    def test_a_narrow_screen_keeps_the_form(self, editor, page_with_blocks):
        editor.set_viewport_size({"width": 700, "height": 900})

        _block(editor, page_with_blocks, 1).dispatch_event("click")
        editor.wait_for_timeout(800)

        assert editor.locator(PANEL).count() == 0

    def test_a_shared_preview_has_no_panel(
        self, live_server_page, admin_user, page_with_blocks
    ):
        link = PreviewLink.objects.create(
            page=page_with_blocks,
            created_by=admin_user,
            expires_at=timezone.now() + timedelta(days=1),
        )
        live_server_page.goto(reverse("orion_shared_preview", args=[link.token]))
        block = live_server_page.locator("[data-block-id]").nth(1)

        block.click()
        live_server_page.wait_for_timeout(500)

        assert live_server_page.locator(PANEL).count() == 0
        assert block.evaluate("(el) => el.style.outline") == ""
