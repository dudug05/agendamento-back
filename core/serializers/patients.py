from rest_framework.serializers import ModelSerializer
from core.models import Patient

class PatientSerializer(ModelSerializer):
    class Meta:
        model = Patient
        fields = ['id' ,'name', 'date_of_birth', 'email', 'phone_number', 'cpf', 'endereco']