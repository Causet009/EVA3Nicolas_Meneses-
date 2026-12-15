from rest_framework import serializers

from .models import Editorial, Comic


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