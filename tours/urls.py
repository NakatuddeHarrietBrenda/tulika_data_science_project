from rest_framework.routers import DefaultRouter
from .views import TourPackageViewSet, BookingViewSet

router = DefaultRouter()
router.register(r'packages', TourPackageViewSet)
router.register(r'bookings', BookingViewSet)

urlpatterns = router.urls