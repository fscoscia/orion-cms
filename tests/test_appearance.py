import pytest
from django.contrib.auth.models import Group
from django.core.exceptions import ValidationError
from django.urls import reverse
from wagtail.models import ModelLogEntry

from orion.appearance import views
from orion.appearance.css import build_css
from orion.appearance.models import AppearanceSettings
from orion.appearance.tones import accent_pair, primary_scale
from orion.editor.roles import ADMINISTRATORS_GROUP, EDITORS_GROUP

pytestmark = pytest.mark.django_db


def _lightness(hex_color):
    channels = [int(hex_color[index : index + 2], 16) for index in (1, 3, 5)]
    return (max(channels) + min(channels)) / 2


def _set(**values):
    appearance = AppearanceSettings.load()
    for name, value in values.items():
        setattr(appearance, name, value)
    appearance.save()
    return appearance


def _edit_url():
    appearance = AppearanceSettings.load()
    return reverse(
        "wagtailsettings:edit",
        args=["orion_appearance", "appearancesettings", appearance.pk],
    )


def _login(client, django_user_model, name, group_name):
    user = django_user_model.objects.create_user(
        name, email=f"{name}@example.com", password="x"
    )
    user.groups.add(Group.objects.get(name=group_name))
    client.force_login(user)
    return user


@pytest.fixture
def administrator(client, django_user_model, home_page):
    return _login(client, django_user_model, "jefa", ADMINISTRATORS_GROUP)


@pytest.fixture
def editor(client, django_user_model, home_page):
    return _login(client, django_user_model, "ana", EDITORS_GROUP)


class TestTones:
    def test_the_chosen_color_is_the_600_tone(self):
        assert primary_scale("#157C73")[600] == "#157c73"

    def test_the_tones_go_from_the_lightest_to_the_darkest(self):
        scale = primary_scale("#157c73")

        lightness = [_lightness(scale[tone]) for tone in sorted(scale)]

        assert lightness == sorted(lightness, reverse=True)
        assert sorted(scale) == [50, 100, 200, 300, 400, 500, 600, 700, 800, 900]

    @pytest.mark.parametrize("color", ["#ffffff", "#000000", "#ff0000", "#808080"])
    def test_any_color_gives_a_full_scale(self, color):
        assert len(primary_scale(color)) == 10

    def test_the_accent_keeps_the_chosen_color_and_adds_a_darker_one(self):
        pair = accent_pair("#f2734f")

        assert pair[500] == "#f2734f"
        assert _lightness(pair[600]) < _lightness(pair[500])


class TestCss:
    def test_empty_changes_nothing(self):
        assert build_css(AppearanceSettings()) == ""

    def test_colors_typography_size_and_corners(self):
        css = build_css(
            AppearanceSettings(
                primary_color="#112233",
                accent_color="#aa5500",
                font_pairing="classic",
                text_size="large",
                corners="square",
            )
        )

        assert "--color-primary-600:#112233" in css
        assert "--color-primary-50:" in css
        assert "--color-accent-500:#aa5500" in css
        assert '--font-display:"Orion Young Serif"' in css
        assert "html{font-size:112.5%}" in css
        assert "--radius-lg:0rem" in css

    @pytest.mark.parametrize(
        "value", ["red", "#12345", "#gggggg", "#112233}", "#112233</style>", "}"]
    )
    def test_a_value_that_is_not_a_color_never_reaches_the_css(self, value):
        css = build_css(AppearanceSettings(primary_color=value, accent_color=value))

        assert css == ""

    def test_an_unknown_option_is_ignored(self):
        css = build_css(
            AppearanceSettings(font_pairing="x", text_size="x", corners="x")
        )

        assert css == ""


class TestValidation:
    @pytest.mark.parametrize("value", ["red", "#12345", "#112233}", "<script>"])
    def test_an_invalid_color_is_rejected(self, value):
        appearance = AppearanceSettings(primary_color=value)

        with pytest.raises(ValidationError) as error:
            appearance.full_clean(exclude=["site"])

        assert "primary_color" in error.value.message_dict

    def test_an_empty_appearance_is_valid(self):
        AppearanceSettings().full_clean(exclude=["site"])


class TestPage:
    def test_without_values_nothing_is_added_to_the_head(self, client, home_page):
        html = client.get("/").content.decode()

        assert "--color-primary-600:" not in html
        assert "font-size:" not in html.split("</head>")[0]

    def test_with_values_the_page_defines_the_variables(self, client, home_page):
        _set(primary_color="#112233", font_pairing="classic", text_size="large")

        html = client.get("/").content.decode()

        assert "--color-primary-600:#112233" in html
        assert "html{font-size:112.5%}" in html
        assert "figtree-latin.woff2" in html
        assert "young-serif-400-latin.woff2" in html

    def test_it_loads_after_the_stylesheets_so_it_wins(self, client, home_page):
        _set(primary_color="#112233")

        html = client.get("/").content.decode()

        assert html.index("orion.css") < html.index("--color-primary-600:#112233")

    def test_no_font_comes_from_an_external_service(self, client, home_page):
        _set(font_pairing="legible")

        html = client.get("/").content.decode()

        assert "fonts.googleapis.com" not in html
        assert "fonts.gstatic.com" not in html
        assert "atkinson-hyperlegible-next-400-latin.woff2" in html

    def test_the_style_carries_the_nonce(self, client, home_page):
        _set(primary_color="#112233")

        html = client.get("/").content.decode()

        assert '<style nonce="' in html

    def test_saving_empties_the_page_cache(self, home_page, monkeypatch):
        calls = []
        monkeypatch.setattr(
            "orion.core.cache.signals.clear_page_cache", lambda: calls.append(1)
        )

        _set(primary_color="#112233")

        assert calls


class TestAdmin:
    def test_an_administrator_opens_the_setting(self, client, administrator):
        response = client.get(_edit_url())

        assert response.status_code == 200
        html = response.content.decode()
        assert "orion-color" in html
        assert reverse("orion_appearance_reset") in html

    def test_an_administrator_saves_a_color(self, client, administrator):
        response = client.post(
            _edit_url(),
            {
                "primary_color": "#112233",
                "accent_color": "",
                "font_pairing": "modern",
                "text_size": "",
                "corners": "",
            },
        )

        assert response.status_code == 302
        appearance = AppearanceSettings.load()
        assert appearance.primary_color == "#112233"
        assert appearance.font_pairing == "modern"

    def test_an_invalid_color_is_not_saved(self, client, administrator):
        response = client.post(
            _edit_url(), {"primary_color": "red}", "accent_color": ""}
        )

        assert response.status_code == 200
        assert AppearanceSettings.load().primary_color == ""

    def test_low_contrast_does_not_block_saving(self, client, administrator):
        response = client.post(
            _edit_url(), {"primary_color": "#fafafa", "accent_color": ""}
        )

        assert response.status_code == 302
        assert AppearanceSettings.load().primary_color == "#fafafa"

    def test_an_editor_cannot_open_or_save_it(self, client, editor):
        url = _edit_url()

        assert client.get(url).status_code in (302, 403)
        client.post(url, {"primary_color": "#112233"})
        assert AppearanceSettings.load().primary_color == ""

    def test_the_menu_is_for_administrators_only(
        self, client, django_user_model, home_page
    ):
        _login(client, django_user_model, "ana", EDITORS_GROUP)
        menu = client.get(reverse("wagtailadmin_home")).content.decode()
        assert "appearancesettings" not in menu

        _login(client, django_user_model, "jefa", ADMINISTRATORS_GROUP)
        menu = client.get(reverse("wagtailadmin_home")).content.decode()
        assert "appearancesettings" in menu


class TestReset:
    URL = reverse("orion_appearance_reset")

    def test_it_erases_every_value_and_records_who_did_it(self, client, administrator):
        _set(
            primary_color="#112233",
            accent_color="#aa5500",
            font_pairing="modern",
            text_size="large",
            corners="round",
        )

        response = client.post(self.URL)

        assert response.status_code == 302
        appearance = AppearanceSettings.load()
        assert appearance.is_empty
        entry = ModelLogEntry.objects.get(action=views.RESET_ACTION)
        assert entry.user == administrator

    def test_the_site_goes_back_to_its_design(self, client, administrator):
        _set(primary_color="#112233")

        client.post(self.URL)

        assert "--color-primary-600:" not in client.get("/").content.decode()

    def test_an_editor_cannot_reset(self, client, editor):
        _set(primary_color="#112233")

        response = client.post(self.URL)

        # Wagtail's admin answers a refused request with a redirect and a message.
        assert response.status_code in (302, 403)
        assert AppearanceSettings.load().primary_color == "#112233"
        assert not ModelLogEntry.objects.filter(action=views.RESET_ACTION).exists()

    def test_only_post_is_allowed(self, client, administrator):
        assert client.get(self.URL).status_code == 405
