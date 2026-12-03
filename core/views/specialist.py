from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated
from core.models.specialist import Specialist
from core.serializers.specialist import SpecialistSerializers

class SpecialistViewSet(ModelViewSet):
    #permission_classes = [IsAuthenticated]
    queryset = Specialist.objects.all()
    serializer_class = SpecialistSerializers
    
 