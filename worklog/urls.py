from rest_framework.routers import DefaultRouter

from worklog.views import WorkItemViewSet

router = DefaultRouter()
router.register("work-items", WorkItemViewSet, basename="work-item")

urlpatterns = router.urls
