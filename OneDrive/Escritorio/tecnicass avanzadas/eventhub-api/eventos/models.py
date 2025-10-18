from django.db import models
from django.core.exceptions import ValidationError
from django.utils import timezone

# Modelo que representa un evento
class Evento(models.Model):
    nombre = models.CharField(max_length=100, unique=True)  # No se permiten nombres duplicados
    descripcion = models.TextField()
    fecha = models.DateField()
    ubicacion = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre

    # Validación personalizada: la fecha no puede ser anterior a hoy
    def clean(self):
        if self.fecha < timezone.now().date():
            raise ValidationError("La fecha del evento no puede ser anterior a hoy.")

# Modelo que representa un asistente vinculado a un evento
class Asistente(models.Model):
    nombre = models.CharField(max_length=100)
    email = models.EmailField()
    evento = models.ForeignKey(Evento, related_name='asistentes', on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.nombre} ({self.email})"

    # Validación personalizada: evitar duplicados por email en el mismo evento
    def clean(self):
        if Asistente.objects.filter(email=self.email, evento=self.evento).exclude(pk=self.pk).exists():
            raise ValidationError("Este asistente ya está registrado para este evento.")

# Modelo que representa un comentario vinculado a un evento
class Comentario(models.Model):
    evento = models.ForeignKey(Evento, related_name='comentarios', on_delete=models.CASCADE)
    autor = models.CharField(max_length=100)
    contenido = models.TextField()
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Comentario de {self.autor} en {self.evento.nombre}"
