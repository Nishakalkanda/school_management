from django.db import models


class TimeStampedModel(models.Model):
    """
    Adds created_at and updated_at to child models.
    """

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class ActiveModel(models.Model):
    """
    Adds active/inactive status to child models.
    """

    is_active = models.BooleanField(default=True)

    class Meta:
        abstract = True