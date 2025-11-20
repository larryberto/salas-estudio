from django.db import models
from django.utils import timezone
from datetime import timedelta

class Sala(models.Model):
    nombre = models.CharField(max_length=100)
    capacidad = models.PositiveIntegerField()
    activa = models.BooleanField(default=True, verbose_name="Habilitada por Admin")

    def __str__(self):
        return self.nombre

    @property
    def esta_disponible(self):
        ahora = timezone.now()
        reservas_activas = self.reserva_set.filter(
            fecha_inicio__lte=ahora,
            fecha_termino__gte=ahora
        )
        return not reservas_activas.exists()

    def get_reserva_actual(self):
        ahora = timezone.now()
        return self.reserva_set.filter(
            fecha_inicio__lte=ahora,
            fecha_termino__gte=ahora
        ).first()

class Reserva(models.Model):
    sala = models.ForeignKey(Sala, on_delete=models.CASCADE)
    rut_usuario = models.CharField(max_length=12, verbose_name="RUT del solicitante")
    fecha_inicio = models.DateTimeField(default=timezone.now)
    fecha_termino = models.DateTimeField(blank=True, null=True, verbose_name="Fecha de Término")
    
    def save(self, *args, **kwargs):
        if not self.fecha_termino:
            if not self.fecha_inicio:
                self.fecha_inicio = timezone.now()
            self.fecha_termino = self.fecha_inicio + timedelta(hours=2)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Reserva {self.sala} - {self.rut_usuario}"