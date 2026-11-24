"""Administrators change the appearance of the site; Editors do not."""

from django.db import migrations

from orion.core.permissions import ensure_permissions

ADMINISTRATORS = "Administradores"
CODENAMES = ["change_appearancesettings"]


def _permissions(apps):
    return apps.get_model("auth", "Permission").objects.filter(
        content_type__app_label="orion_appearance", codename__in=CODENAMES
    )


def forwards(apps, schema_editor):
    administrators = (
        apps.get_model("auth", "Group").objects.filter(name=ADMINISTRATORS).first()
    )
    if administrators is None:
        return
    ensure_permissions(apps, "orion_appearance")
    administrators.permissions.add(*_permissions(apps))


def backwards(apps, schema_editor):
    administrators = (
        apps.get_model("auth", "Group").objects.filter(name=ADMINISTRATORS).first()
    )
    if administrators is not None:
        administrators.permissions.remove(*_permissions(apps))


class Migration(migrations.Migration):
    dependencies = [
        ("orion_appearance", "0001_initial"),
        ("orion_editor", "0004_search_promotion_permissions"),
    ]

    operations = [migrations.RunPython(forwards, backwards)]
