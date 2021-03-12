from rest_framework.routers import DefaultRouter

from .views import DiscussionThreadViewSet

router = DefaultRouter()
router.register("threads", DiscussionThreadViewSet, basename="discussion-thread")
urlpatterns = router.urls
