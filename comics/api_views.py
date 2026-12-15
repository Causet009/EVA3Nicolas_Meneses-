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
    queryset = Comic.objects.filter(disponible=True)
    serializer_class = ComicSerializer
    permission_classes = [AllowAny]