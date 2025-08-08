from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('cashflow.urls')),  # Makes http://127.0.0.1:8000/ go to your app
]


