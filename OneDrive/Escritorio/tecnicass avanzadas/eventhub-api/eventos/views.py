from rest_framework import viewsets
from django_filters.rest_framework import DjangoFilterBackend
from .models import Evento, Asistente, Comentario
from .serializers import EventoSerializer, AsistenteSerializer, ComentarioSerializer
from .filters import EventoFilter

class EventoViewSet(viewsets.ModelViewSet):
    queryset = Evento.objects.all()
    serializer_class = EventoSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_class = EventoFilter

class AsistenteViewSet(viewsets.ModelViewSet):
    queryset = Asistente.objects.all()
    serializer_class = AsistenteSerializer

class ComentarioViewSet(viewsets.ModelViewSet):
    queryset = Comentario.objects.all()
    serializer_class = ComentarioSerializer
