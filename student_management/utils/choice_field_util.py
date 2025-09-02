# utils/choice_field_util.py
from django.db import models

def get_choice_fields(model_class):
    """
    Returns a list of choice fields in the model.

    Each element is an object:
    {
        "field_name": str,
        "relation_model": model or None,
        "choices": list or None  # Only for non-relational choice fields
    }
    """
    choice_fields = []

    for field in model_class._meta.get_fields():
        if getattr(field, 'is_choice_field', False):
            info = {
                "field_name": field.name,
                "relation_model": None,
                "choices": None
            }

            # Relational choice field
            if isinstance(field, (models.ForeignKey, models.ManyToManyField, models.OneToOneField)):
                info["relation_model"] = field.remote_field.model
            # Non-relational choice field (e.g., CharField with choices)
            elif hasattr(field, 'choices') and field.choices:
                # Convert choices to [{"value": val, "label": label}, ...] format
                info["choices"] = [{"value": val, "label": label} for val, label in field.choices]

            choice_fields.append(info)

    return choice_fields
