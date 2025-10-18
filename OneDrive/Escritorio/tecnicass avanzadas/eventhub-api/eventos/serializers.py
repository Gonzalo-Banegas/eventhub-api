from rest_framework import serializers
from .models import Evento, Asistente, Comentario

class ComentarioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comentario
        fields = '__all__'

class AsistenteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Asistente
        fields = '__all__'

    # Validación personalizada: evitar duplicados por email en el mismo evento
    def validate(self, data):
        # Extraemos el email y el evento del asistente que se está creando
        email = data.get('email')
        evento = data.get('evento')

        # Verificamos si ya existe un asistente con ese email en ese evento
        if Asistente.objects.filter(email=email, evento=evento).exists():
            raise serializers.ValidationError("Este asistente ya está registrado para este evento.")

        return data

class EventoSerializer(serializers.ModelSerializer):
    asistentes = AsistenteSerializer(many=True, read_only=True)
    comentarios = ComentarioSerializer(many=True, read_only=True)
    _links = serializers.SerializerMethodField()

    class Meta:
        model = Evento
        fields = ['id', 'nombre', 'descripcion', 'fecha', 'ubicacion', 'asistentes', 'comentarios', '_links']

    def get__links(self, obj):
        request = self.context.get('request')
        return {
            'self': request.build_absolute_uri(f'/v1/eventos/{obj.id}/'),
            'asistentes': request.build_absolute_uri(f'/v1/asistentes/?evento={obj.id}'),
            'comentarios': request.build_absolute_uri(f'/v1/comentarios/?evento={obj.id}')
        }

    # Validación activa: llama a clean() antes de guardar
    def validate(self, data):
        instance = Evento(**data)
        instance.clean()  # Ejecuta la validación de fecha
        return data
