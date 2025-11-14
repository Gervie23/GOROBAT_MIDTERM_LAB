# project/urls.py

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),  # Admin panel
    path('', include('app.urls')),    # App-level URLs (e.g., your app "app" with HomePageView)
]
