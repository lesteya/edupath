from rest_framework.routers import DefaultRouter

from .views import CodingLabViewSet

router = DefaultRouter()
router.register("", CodingLabViewSet, basename="coding-lab")
urlpatterns = router.urls
