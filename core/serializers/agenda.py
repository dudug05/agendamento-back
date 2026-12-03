from rest_framework.serializers import ModelSerializer
from rest_framework import serializers

from core.models.agenda import Agenda


class AgendaReadSerializer(serializers.ModelSerializer):
    patient_id = serializers.IntegerField(
        source='patient.id',
        read_only=True
    )
    specialist_id = serializers.IntegerField(
        source='specialist.id',
        read_only=True
    )
    patient_name = serializers.CharField(
        source='patient.name',
        read_only=True
    )

    specialist_name = serializers.CharField(
        source='specialist.name',
        read_only=True
    )
    specialist_category = serializers.CharField(
        source='specialist.category',
        read_only=True
    )
    class Meta:
        model = Agenda
        fields = ['id', 
                  'title', 
                  'patient_name', 
                  'patient_id', 
                  'specialist_name' , 
                  'specialist_id',
                  'specialist_category',
                  'description', 
                  'date_start'
                  ]

class AgendaWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Agenda
        fields = ['id', 'title', 'patient', 'specialist','description', 'date_start']
