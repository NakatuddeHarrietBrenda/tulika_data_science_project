
from django.contrib import admin
from django.urls import path, include
from . import views

# urlpatterns = [
#     path('admin/', admin.site.urls),
#     path('api/', include('tours.urls')),
#      path('dashboard/', views.dashboard, name='dashboard'),
# ]


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('tours.urls')),
]