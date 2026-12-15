from rest_framework.routers import DefaultRouter

from .api_views import EditorialViewSet, ComicViewSet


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

urlpatterns = router.urls