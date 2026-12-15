import uuid

from django.core.exceptions import ValidationError as DjangoValidationError
from django.db import transaction
from django.db.models import F

from rest_framework import serializers

from .models import Editorial, Comic, Reserva
from .forms import validar_rut_chileno


class EditorialSerializer(serializers.ModelSerializer):

    class Meta:
        model = Editorial
        fields = ['id', 'nombre']


class ComicSerializer(serializers.ModelSerializer):

    editorial = serializers.CharField(
        source='editorial.nombre',
        read_only=True
    )

    agotado = serializers.SerializerMethodField()

    class Meta:
        model = Comic

        fields = [
            'id',
            'titulo',
            'editorial',
            'numero_tomo',
            'precio',
            'tapa_dura',
            'stock',
            'disponible',
            'descripcion',
            'portada',
            'agotado',
        ]

    def get_agotado(self, obj):
        return obj.stock == 0


class ComicStaffSerializer(serializers.ModelSerializer):

    precio = serializers.IntegerField(min_value=1)
    stock = serializers.IntegerField(min_value=0)

    class Meta:
        model = Comic

        fields = [
            'precio',
            'stock',
            'disponible',
        ]

    def validate(self, attrs):
        permitidos = {'precio', 'stock', 'disponible'}

        no_permitidos = (
            set(self.initial_data.keys()) - permitidos
        )

        if no_permitidos:
            raise serializers.ValidationError(
                'Solo se permite modificar precio, '
                'stock y disponibilidad.'
            )

        return attrs


class ReservaSerializer(serializers.ModelSerializer):

    usuario = serializers.CharField(
        source='usuario.username',
        read_only=True
    )

    titulo_comic = serializers.CharField(
        source='comic.titulo',
        read_only=True
    )

    cantidad = serializers.IntegerField(
        min_value=1,
        max_value=3
    )

    total = serializers.SerializerMethodField()

    class Meta:
        model = Reserva

        fields = [
            'id',
            'codigo',
            'usuario',
            'comic',
            'titulo_comic',
            'nombre',
            'email',
            'rut',
            'cantidad',
            'fecha_reserva',
            'total',
        ]

        read_only_fields = [
            'id',
            'codigo',
            'nombre',
            'email',
            'fecha_reserva',
        ]

    def get_total(self, obj):
        return obj.comic.precio * obj.cantidad

    def validate_rut(self, value):
        try:
            return validar_rut_chileno(value)

        except DjangoValidationError as error:
            raise serializers.ValidationError(
                error.messages
            )

    def create(self, validated_data):
        usuario = self.context['request'].user
        comic = validated_data['comic']
        cantidad = validated_data['cantidad']

        with transaction.atomic():

            actualizados = Comic.objects.filter(
                id=comic.id,
                disponible=True,
                stock__gte=cantidad
            ).update(stock=F('stock') - cantidad)

            if not actualizados:
                comic.refresh_from_db()

                if not comic.disponible:
                    raise serializers.ValidationError({
                        'comic': 'Este cómic no está disponible.'
                    })

                if comic.stock == 0:
                    raise serializers.ValidationError({
                        'comic': 'Este cómic está agotado.'
                    })

                raise serializers.ValidationError({
                    'cantidad':
                    f'Solo hay {comic.stock} unidades disponibles.'
                })

            reserva = Reserva.objects.create(
                usuario=usuario,
                nombre=usuario.first_name or usuario.username,
                email=usuario.email,
                codigo=uuid.uuid4().hex[:10].upper(),
                **validated_data
            )

        return reserva