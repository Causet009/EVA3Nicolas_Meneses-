from django.urls import path
from rest_framework.routers import DefaultRouter

from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

from .api_views import (
    EditorialViewSet,
    ComicViewSet,
    ReservaViewSet,
)


router = DefaultRouter()

router.register(
    'editoriales',
    EditorialViewSet,
    basename='editoriales'
)

router.register(
    'comics',
    ComicViewSet,
    basename='comics'
)

router.register(
    'reservas',
    ReservaViewSet,
    basename='reservas'
)


urlpatterns = [
    path(
        'token/',
        TokenObtainPairView.as_view(),
        name='token_obtain_pair'
    ),

    path(
        'token/refresh/',
        TokenRefreshView.as_view(),
        name='token_refresh'
    ),
]

urlpatterns += router.urls