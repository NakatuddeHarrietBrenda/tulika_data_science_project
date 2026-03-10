# tours/urls.py
from rest_framework.routers import DefaultRouter
from .views import TourPackageViewSet, BookingViewSet
from django.urls import path, include 
from . import views

# DRF API
router = DefaultRouter()
router.register(r'packages', TourPackageViewSet)
router.register(r'bookings', BookingViewSet)
api_urlpatterns = router.urls  # returns JSON

# Template pages
urlpatterns = [
    path('dashboard/', views.dashboard, name='dashboard'),
    path('packages/', views.package_list, name='packages'),
    path('bookings/', views.booking_list, name='bookings'),
    path('customers/', views.customer_list, name='customers'),
    path('reviews/', views.review_list, name='reviews'),
]

# Combine API + template URLs
urlpatterns += [path('api/', include(api_urlpatterns))]