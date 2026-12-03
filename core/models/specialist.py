from django.db import models


class Specialist(models.Model):
    name = models.CharField(max_length=50)
    email = models.EmailField(max_length=50)
    phone_number = models.CharField(max_length=15)
    category = models.CharField(max_length=30)
    doc_profissional = models.CharField(max_length=30)
    biography = models.TextField()
    
    
    def __str__(self):
        return f"Nº: {self.id} Name: {self.name}"