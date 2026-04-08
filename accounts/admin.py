from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, CustomerProfile

import matplotlib.pyplot as plt
import io
import urllib
import base64
from itertools import count
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, CustomerProfile


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ('username', 'email', 'user_type', 'is_staff', 'is_active')
    list_filter = ('user_type', 'is_staff', 'is_active')
    search_fields = ('username', 'email')
    ordering = ('-date_joined',)

    class Media:
        css = {
            'all': ('css/custom_admin.css',)
        }

@admin.register(CustomerProfile)
class CustomerProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'date_of_birth')
    search_fields = ('user__username',)

    # def booking_count_chart(self, obj):
    #     # Example: number of bookings per customer
    #     qs = obj.user.booking_set.values('status').annotate(count=Count('id'))
    #     statuses = [x['status'] for x in qs]
    #     counts = [x['count'] for x in qs]

    #     plt.figure(figsize=(2,1.5))
    #     plt.bar(statuses, counts)
    #     buf = io.BytesIO()
    #     plt.savefig(buf, format='png')
    #     plt.close()
    #     buf.seek(0)
    #     string = base64.b64encode(buf.read())
    #     uri = urllib.parse.quote(string)
    #     return format_html('<img src="data:image/png;base64,{}"/>', uri)
    
    # booking_count_chart.short_description = "Bookings Chart"


    
    class Media:
        css = {
            'all': ('css/custom_admin.css',)
        }

