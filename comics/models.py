from django.db import models
from django.contrib.auth.models import User


class Editorial(models.Model):
    nombre = models.CharField(max_length=100, unique=True)

    class Meta:
        ordering = ['nombre']

    def __str__(self):
        return self.nombre


class Comic(models.Model):
    editorial = models.ForeignKey(
        Editorial,
        on_delete=models.CASCADE,
        related_name='comics'
    )

    titulo = models.CharField(max_length=150)
    numero_tomo = models.PositiveIntegerField()
    precio = models.PositiveIntegerField()
    tapa_dura = models.BooleanField(default=False)
    stock = models.PositiveIntegerField(default=0)
    disponible = models.BooleanField(default=True)
    descripcion = models.TextField(blank=True)

    portada = models.ImageField(
        upload_to='portadas/',
        blank=True,
        null=True
    )

    class Meta:
        ordering = ['titulo']

    def __str__(self):
        return f"{self.titulo} - Tomo {self.numero_tomo}"


class Reserva(models.Model):
    usuario = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='reservas',
        null=True,
        blank=True
    )

    comic = models.ForeignKey(
        Comic,
        on_delete=models.CASCADE,
        related_name='reservas'
    )

    nombre = models.CharField(max_length=100)
    email = models.EmailField()
    rut = models.CharField(max_length=12)
    cantidad = models.PositiveIntegerField()
    fecha_reserva = models.DateTimeField(auto_now_add=True)
    codigo = models.CharField(max_length=20, unique=True)

    class Meta:
        ordering = ['-fecha_reserva']

    def __str__(self):
        return f"{self.codigo} - {self.nombre} - {self.comic}"