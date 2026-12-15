from rest_framework import viewsets, mixins
from rest_framework.permissions import AllowAny

from .models import Editorial, Comic
from .serializers import EditorialSerializer, ComicSerializer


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