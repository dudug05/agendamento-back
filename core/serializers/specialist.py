from rest_framework.serializers import ModelSerializer

from core.models import Specialist

class SpecialistSerializers(ModelSerializer):
    class Meta:
        model = Specialist
        fields = ['id', 'name', 'email', 'category', 'phone_number', 'doc_profissional', 'biography']