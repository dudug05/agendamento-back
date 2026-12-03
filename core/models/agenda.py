from django.db import models

from core.models.patients import Patient
from core.models.specialist import Specialist


class Agenda(models.Model):
    title = models.CharField(max_length=200)
    specialist = models.ForeignKey(
        Specialist, 
        on_delete=models.CASCADE,
        related_name='agendas'
    )
    patient = models.ForeignKey(
        Patient, 
        on_delete=models.CASCADE, 
        related_name='agendas'
        )
    description = models.TextField(blank=True)
    date_start =  models.DateField()

    def __str__(self):
        return f'{self.patient} - {self.date.strftime("%Y-%m-%d %H:%M")}'