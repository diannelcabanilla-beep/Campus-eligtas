from rest_framework import serializers
from .models import Building, Node, Incident, SystemSetting

class BuildingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Building
        fields = '__all__'

class NodeSerializer(serializers.ModelSerializer):
    building_name = serializers.ReadOnlyField(source='building.name')

    class Meta:
        model = Node
        fields = '__all__'

class IncidentSerializer(serializers.ModelSerializer):
    building_name = serializers.ReadOnlyField(source='building.name')

    class Meta:
        model = Incident
        fields = '__all__'

class SystemSettingSerializer(serializers.ModelSerializer):
    class Meta:
        model = SystemSetting
        fields = '__all__'