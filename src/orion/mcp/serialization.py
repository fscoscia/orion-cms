"""Turn model instances and blocks into plain data an assistant can read."""

from django.db.models.fields.files import FieldFile
from wagtail import blocks
from wagtail.fields import StreamField

from orion.core.blocks import HighlightedTitleBlock

MAX_BLOCK_DEPTH = 5


def describe_rich_text_input(block):
    """What a caller may send for a rich text block, with a short example.

    The text is normalized to the features of the block, so anything else is dropped.
    """
    features = list(block.features) if block.features else None
    bold = features is None or "bold" in features
    example = "<p>Some <b>bold</b> words</p>" if bold else "<p>Some words</p>"
    input_info = {
        "accepts": "Plain text, or HTML limited to the features. Plain text is "
        "wrapped in <p>.",
        "features": features if features is not None else "default",
        "example": example,
    }
    if isinstance(block, HighlightedTitleBlock):
        input_info["note"] = "A single paragraph."
    return input_info


def field_value(instance, field):
    """The stored value of a field, as plain data."""
    value = field.value_from_object(instance)
    if isinstance(field, StreamField):
        return value.get_prep_value() if value is not None else []
    if isinstance(value, FieldFile):
        return value.name
    if value is None or isinstance(value, (bool, int, float, str, dict, list)):
        return value
    if hasattr(value, "isoformat"):
        return value  # dates and times; the JSON encoder writes them out
    return str(value)


def instance_data(instance, exclude=()):
    """The concrete fields of an instance by name; related objects as their id."""
    return {
        field.name: field_value(instance, field)
        for field in instance._meta.concrete_fields
        if field.name not in exclude
    }


def describe_block(block, name=None, depth=0):
    """A block with its type, label and, for nested blocks, its children."""
    info = {
        "name": name,
        "type": type(block).__name__,
        "label": str(block.label) if getattr(block, "label", None) else None,
        "required": block.required,
    }
    if isinstance(block, blocks.RichTextBlock):
        info["input"] = describe_rich_text_input(block)
    if depth >= MAX_BLOCK_DEPTH:
        return info
    if isinstance(block, (blocks.StructBlock, blocks.StreamBlock)):
        info["children"] = [
            describe_block(child, child_name, depth + 1)
            for child_name, child in block.child_blocks.items()
        ]
    elif isinstance(block, blocks.ListBlock):
        info["item"] = describe_block(block.child_block, None, depth + 1)
    elif isinstance(block, blocks.ChoiceBlock):
        info["choices"] = [
            str(value)
            for value, _label in block.field.choices
            if not isinstance(_label, (list, tuple))
        ]
    return info
