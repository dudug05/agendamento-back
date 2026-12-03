from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated
from core.models.agenda import Agenda
from core.serializers.agenda import AgendaReadSerializer, AgendaWriteSerializer

class AgendaViewSet(ModelViewSet):
    #permission_classes = [IsAuthenticated]
    queryset = Agenda.objects.all()
    
    def get_serializer_class(self):
        if self.action in ['list', 'retrieve']:
            return AgendaReadSerializer
        return AgendaWriteSerializer
    
    