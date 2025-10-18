from django_filters import rest_framework as filters
from .models import Evento

class EventoFilter(filters.FilterSet):
    nombre = filters.CharFilter(lookup_expr='icontains')
    fecha = filters.DateFilter()
    ubicacion = filters.CharFilter(lookup_expr='icontains')

    class Meta:
        model = Evento
        fields = ['nombre', 'fecha', 'ubicacion']
