from rest_framework.viewsets import ModelViewSet

from core.models.evolution import Evolution
from core.serializers.evolution import EvolutionWriteSerializer, EvolutionReadSerializer

class EvolutionViewSet(ModelViewSet):
    queryset = Evolution.objects.all()
    
    def get_serializer_class(self):
        if self.action in ['list', 'retrieve']:
            return EvolutionReadSerializer
        return EvolutionWriteSerializer