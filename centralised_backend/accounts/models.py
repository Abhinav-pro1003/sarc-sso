from django.db import models
from django.core.validators import RegexValidator

hostel_validator = RegexValidator(
    regex=r"^[Hh]([1-9]|[1-2][0-9])$",
    message="Hostel must be H1-H29 or h1-h29",
)

roll_validator = RegexValidator(
    regex=r"^2[0-9][Bb][0-9]{4}$",
    message="Roll number format: 2XBXXXX (case-insensitive B)",
)


class Member(models.Model):
    username = models.CharField(max_length=50, unique=True)
    name = models.CharField(max_length=100)
    roll_number = models.CharField(max_length=20, unique=True, validators=[roll_validator])
    hostel_number = models.CharField(max_length=10, validators=[hostel_validator])
    password = models.CharField(max_length=128)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.username
