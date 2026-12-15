from rest_framework import viewsets, mixins
from rest_framework.permissions import AllowAny, IsAuthenticated

from .models import Editorial, Comic, Reserva

from .serializers import (
    EditorialSerializer,
    ComicSerializer,
    ReservaSerializer,
)


class EditorialViewSet(
    mixins.ListModelMixin,
    viewsets.GenericViewSet
):
    queryset = Editorial.objects.all()
    serializer_class = EditorialSerializer
    permission_classes = [AllowAny]


class ComicViewSet(
    mixins.ListModelMixin,
    mixins.RetrieveModelMixin,
    viewsets.GenericViewSet
):
    serializer_class = ComicSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        comics = Comic.objects.filter(
            disponible=True
        ).select_related('editorial')

        if self.action == 'list':

            editorial = self.request.query_params.get(
                'editorial'
            )

            buscar = self.request.query_params.get(
                'buscar'
            )

            if editorial:
                if not editorial.isascii() or not editorial.isdigit():
                    return comics.none()

                comics = comics.filter(
                    editorial_id=editorial
                )

            if buscar:
                comics = comics.filter(
                    titulo__icontains=buscar
                )

        return comics


class ReservaViewSet(
    mixins.ListModelMixin,
    mixins.RetrieveModelMixin,
    mixins.CreateModelMixin,
    viewsets.GenericViewSet
):
    serializer_class = ReservaSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Reserva.objects.filter(
            usuario=self.request.user
        ).select_related(
            'comic',
            'usuario'
        ).order_by('-fecha_reserva')