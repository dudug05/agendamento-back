from rest_framework.serializers import ModelSerializer
from rest_framework import serializers

from core.models.evolution import Evolution

class EvolutionReadSerializer(serializers.ModelSerializer):
    patient_name = serializers.CharField(
        source='patient.name',
        read_only=True
    )
    patient_id = serializers.IntegerField(
        source='patient.id',
        read_only=True
    )
    specialist_name = serializers.CharField(
        source='specialist.name',
        read_only=True
    )
    specialist_id = serializers.IntegerField(
        source='specialist.id',
        read_only=True
    )
    class Meta:
        model = Evolution
        fields = [ 'patient_name','patient_id', 'specialist_name' , 'specialist_id' ,'notes', 'date_end'] 
        
class EvolutionWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Evolution
        fields = ['patient', 'notes', 'specialist', 'date_end'] 