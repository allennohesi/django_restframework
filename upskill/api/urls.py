from django.urls import path, include

urlpatterns = [
    # Authentication endpoint
    path('', include('upskill.api.users_endpoint.urls')),  # login/, users/
    
    # Items endpoints  
    path('', include('upskill.api.items_endpoint.urls')),  # items/
]