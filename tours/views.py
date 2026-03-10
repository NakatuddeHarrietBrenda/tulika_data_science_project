from django.shortcuts import render
from .models import TourPackage, Booking, Customer, Review
from rest_framework import viewsets
from .serializers import TourPackageSerializer, BookingSerializer

# -------------------------------
# DRF API viewsets
# -------------------------------
class TourPackageViewSet(viewsets.ModelViewSet):
    queryset = TourPackage.objects.all()
    serializer_class = TourPackageSerializer

class BookingViewSet(viewsets.ModelViewSet):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer

# -------------------------------
# HTML template views
# -------------------------------
def dashboard(request):
    return render(request, 'dashboard.html')

def package_list(request):
    packages = TourPackage.objects.all()
    return render(request, 'packages.html', {'packages': packages})

def booking_list(request):
    bookings = Booking.objects.all()
    return render(request, 'bookings.html', {'bookings': bookings})

def customer_list(request):
    customers = Customer.objects.all()
    return render(request, 'customers.html', {'customers': customers})

def review_list(request):
    reviews = Review.objects.all()
    return render(request, 'reviews.html', {'reviews': reviews})