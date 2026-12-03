from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated

from core.models import Patient
from core.serializers.patients import PatientSerializer

class PatientViewSet(ModelViewSet):
    #permission_classes = [IsAuthenticated]
    queryset = Patient.objects.all()
    serializer_class = PatientSerializer