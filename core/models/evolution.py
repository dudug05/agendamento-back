from django.db import models

from core.models.patients import Patient
from core.models.specialist import Specialist

class Evolution(models.Model):
    patient = models.ForeignKey(
        Patient,
        on_delete=models.CASCADE,
        related_name='evolutions'
    )
    specialist = models.ForeignKey(
        Specialist,
        on_delete=models.CASCADE,
        related_name='evolutions'
    )
    notes = models.TextField()
    date_end = models.DateField(null=True, blank=True)


    def __str__(self):
        return f"Evolution for {self.patient.name} - {self.patient.id}"