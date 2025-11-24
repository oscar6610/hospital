from rest_framework import serializers
from .models import Doctor, Madre, Parto, RecienNacido



class DoctorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Doctor
        fields = '__all__'
        


class MadreSerializer(serializers.ModelSerializer):
    class Meta:
        model = Madre
        fields = '__all__'


class PartoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Parto
        fields = '__all__'


class RecienNacidoSerializer(serializers.ModelSerializer):
    class Meta:
        model = RecienNacido
        fields = '__all__'