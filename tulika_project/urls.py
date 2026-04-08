
from django.contrib import admin
from django.urls import path, include
from . import views

admin.site.site_header = " Tulika Tours"
admin.site.site_title = " Book more, Save more, Go more"

# urlpatterns = [
#     path('admin/', admin.site.urls),
#     path('api/', include('tours.urls')),
#      path('dashboard/', views.dashboard, name='dashboard'),
# ]


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('tours.urls')),
]