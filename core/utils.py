from django.db.models import Max


def generate_code(prefix, model, field_name):
    """
    Example:
    EMP0001
    ADM0001
    CMP0001
    """

    latest = (
        model.objects.aggregate(
            Max(field_name)
        )[f"{field_name}__max"]
    )

    if latest:
        number = int(latest.replace(prefix, "")) + 1
    else:
        number = 1

    return f"{prefix}{number:04d}"