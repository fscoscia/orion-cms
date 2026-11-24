import pytest
from django.urls import reverse

from orion.appearance.models import AppearanceSettings

pytestmark = [
    pytest.mark.e2e,
    pytest.mark.django_db(transaction=True, serialized_rollback=True),
]


def _log_in(live_server_page, username, password):
    live_server_page.goto(reverse("wagtailadmin_login"))
    live_server_page.fill("#id_username", username)
    live_server_page.fill("#id_password", password)
    live_server_page.click("button[type=submit]")
    live_server_page.wait_for_url("**/admin/")


def _edit_path():
    appearance = AppearanceSettings.load()
    return reverse(
        "wagtailsettings:edit",
        args=["orion_appearance", "appearancesettings", appearance.pk],
    )


class TestAppearance:
    def test_a_color_is_chosen_in_the_admin_and_shows_on_the_site(
        self, live_server_page, admin_user, home_page
    ):
        _log_in(live_server_page, admin_user.get_username(), "password")
        live_server_page.goto(_edit_path())

        live_server_page.fill("#id_primary_color", "#8a1c1c")
        # The picker follows the text, and the contrast report appears for a color on
        # which white text reads well.
        assert (
            live_server_page.locator(
                "[data-orion-color] input[type=color]"
            ).first.input_value()
            == "#8a1c1c"
        )
        assert live_server_page.locator(".orion-color__contrast").first.is_visible()
        live_server_page.click("footer.footer button[type=submit]")
        live_server_page.wait_for_url(lambda url: "appearancesettings" in url)

        assert AppearanceSettings.load().primary_color == "#8a1c1c"
        live_server_page.goto("/")
        value = live_server_page.evaluate(
            "getComputedStyle(document.documentElement)"
            ".getPropertyValue('--color-primary-600').trim()"
        )
        assert value == "#8a1c1c"

    def test_picking_a_color_fills_the_text(
        self, live_server_page, admin_user, home_page
    ):
        _log_in(live_server_page, admin_user.get_username(), "password")
        live_server_page.goto(_edit_path())

        live_server_page.locator("[data-orion-color] input[type=color]").first.evaluate(
            "(el) => { el.value = '#123456'; "
            "el.dispatchEvent(new Event('input', {bubbles: true})); }"
        )

        assert live_server_page.input_value("#id_primary_color") == "#123456"

    def test_low_contrast_is_reported_and_does_not_block(
        self, live_server_page, admin_user, home_page
    ):
        _log_in(live_server_page, admin_user.get_username(), "password")
        live_server_page.goto(_edit_path())

        live_server_page.fill("#id_primary_color", "#fafafa")

        report = live_server_page.locator(".orion-color__contrast").first
        assert report.get_attribute("data-level") == "low"
        live_server_page.click("footer.footer button[type=submit]")
        live_server_page.wait_for_url(lambda url: "appearancesettings" in url)
        assert AppearanceSettings.load().primary_color == "#fafafa"
