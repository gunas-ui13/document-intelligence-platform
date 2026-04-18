from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    # The Django Admin interface
    path('admin/', admin.site.urls),
    
    # This connects your 'books' app URLs to the root path
    path('', include('books.urls')),
]