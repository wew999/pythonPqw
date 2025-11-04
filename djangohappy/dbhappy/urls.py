from rest_framework.routers import DefaultRouter
from .views import InpViewSet

router = DefaultRouter()
router.register(r'dbhappy', InpViewSet)
urlpatterns = router.urls