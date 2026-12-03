from django.db import models
from django.core.validators import RegexValidator


class Patient(models.Model):
    name = models.CharField(max_length=30)
    date_of_birth = models.DateField()
    email = models.EmailField(unique=True)
    phone_number = models.CharField(max_length=15)
    cpf = models.CharField(
        max_length=14,
        validators=[
            RegexValidator(
                regex=r"^\d{3}\.\d{3}\.\d{3}-\d{2}$",
                message="O CPF deve estar no formato 000.000.000-00",
                code="invalid_cpf",
            )
        ],
    )
    endereco = models.TextField()

    def __str__(self):
        return f"{self.name}"