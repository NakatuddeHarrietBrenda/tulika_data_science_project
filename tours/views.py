from rest_framework import viewsets
from .models import TourPackage, Booking
from .serializers import TourPackageSerializer, BookingSerializer


class TourPackageViewSet(viewsets.ModelViewSet):
    queryset = TourPackage.objects.all()
    serializer_class = TourPackageSerializer


class BookingViewSet(viewsets.ModelViewSet):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer
