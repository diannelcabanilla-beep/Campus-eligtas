from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action
from .models import Building, Node, Incident, SystemSetting
from .serializers import (
    BuildingSerializer, 
    NodeSerializer, 
    IncidentSerializer, 
    SystemSettingSerializer
)

class BuildingViewSet(viewsets.ModelViewSet):
    queryset = Building.objects.all()
    serializer_class = BuildingSerializer

class NodeViewSet(viewsets.ModelViewSet):
    queryset = Node.objects.all()
    serializer_class = NodeSerializer

class IncidentViewSet(viewsets.ModelViewSet):
    queryset = Incident.objects.all().order_by('-created_at')
    serializer_class = IncidentSerializer

class SystemSettingViewSet(viewsets.ViewSet):
    def list(self, request):
        setting, _ = SystemSetting.objects.get_or_create(id=1)
        serializer = SystemSettingSerializer(setting)
        return Response(serializer.data)

    def update(self, request, pk=None):
        setting, _ = SystemSetting.objects.get_or_create(id=1)
        serializer = SystemSettingSerializer(setting, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)