from rest_framework import viewsets, mixins
from rest_framework.permissions import AllowAny, IsAuthenticated

from .models import Editorial, Comic, Reserva
from .permissions import EsStaff

from .serializers import (
    EditorialSerializer,
    ComicSerializer,
    ComicStaffSerializer,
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
    mixins.UpdateModelMixin,
    viewsets.GenericViewSet
):
    serializer_class = ComicSerializer

    http_method_names = [
        'get',
        'patch',
        'head',
        'options',
    ]

    def get_permissions(self):
        if self.action == 'partial_update':
            return [EsStaff()]

        return [AllowAny()]

    def get_serializer_class(self):
        if self.action == 'partial_update':
            return ComicStaffSerializer

        return ComicSerializer

    def get_queryset(self):
        comics = Comic.objects.all().select_related(
            'editorial'
        )

        if not (
            self.request.user.is_authenticated
            and self.request.user.is_staff
        ):
            comics = comics.filter(disponible=True)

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