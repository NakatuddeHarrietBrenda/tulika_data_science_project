from django.db.models import Sum
from django.contrib import admin
from .models import TourPackage, Booking, Payment, Review


@admin.register(TourPackage)
class TourPackageAdmin(admin.ModelAdmin):
    list_display = ('name', 'destination', 'price', 'duration_days', 'created_at')
    search_fields = ('name', 'destination')
    list_filter = ('destination', 'created_at')
    ordering = ('-created_at',)


class PaymentInline(admin.StackedInline):
    model = Payment
    extra = 0
    readonly_fields = ('payment_date',)


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('customer', 'package', 'number_of_people', 'total_price', 'status', 'booking_date')
    list_filter = ('status', 'booking_date')
    search_fields = ('customer__username', 'package__name') 
    ordering = ('-booking_date',)
    inlines = [PaymentInline]


def changelist_view(self, request, extra_context=None):
    response = super().changelist_view(request, extra_context=extra_context)

    try:
        total_revenue = Booking.objects.aggregate(Sum('total_price'))['total_price__sum']
        extra_context = extra_context or {}
        extra_context['total_revenue'] = total_revenue
        response.context_data.update(extra_context)
    except:
        pass

    return response


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('customer', 'package', 'rating', 'review_date')
    list_filter = ('rating', 'review_date')
    search_fields = ('customer__username', 'package__name')


# class AnalyticsAdmin(admin.ModelAdmin):
#     change_list_template = 'admin/analytics_dashboard.html'
    
#     def get_urls(self):
#         urls = super().get_urls()
#         my_urls = [
#             path('dashboard/', self.admin_site.admin_view(self.analytics_view))
#         ]
#         return my_urls + urls

#     def analytics_view(self, request):
#         # Compute analytics here using pandas, numpy, etc.
#         total_bookings = Booking.objects.count()
#         total_customers = User.objects.filter(user_type='customer').count()
#         context = dict(
#             self.admin_site.each_context(request),
#             total_bookings=total_bookings,
#             total_customers=total_customers,
#         )
#         return TemplateResponse(request, "admin/analytics_dashboard.html", context)