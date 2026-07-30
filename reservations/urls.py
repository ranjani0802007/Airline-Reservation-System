from django.urls import path
from . import views

urlpatterns = [
    # Auth
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    
    # Home
    path('', views.home, name='home'),
    
    # Flights
    path('flights/', views.flight_list, name='flight_list'),
    path('flights/create/', views.flight_create, name='flight_create'),
    path('flights/<int:pk>/update/', views.flight_update, name='flight_update'),
    path('flights/<int:pk>/delete/', views.flight_delete, name='flight_delete'),
    
    # Bookings
    path('bookings/', views.booking_list, name='booking_list'),
    path('bookings/create/', views.booking_create, name='booking_create'),
    path('bookings/<int:pk>/', views.booking_detail, name='booking_detail'),
    path('bookings/<int:pk>/update/', views.booking_update, name='booking_update'),
    path('bookings/<int:pk>/delete/', views.booking_delete, name='booking_delete'),
    path('bookings/<int:booking_id>/add-passenger/', views.add_passenger, name='add_passenger'),
    
    # Airlines
    path('airlines/', views.airline_list, name='airline_list'),
    path('airlines/create/', views.airline_create, name='airline_create'),
    path('airlines/<int:pk>/update/', views.airline_update, name='airline_update'),
    path('airlines/<int:pk>/delete/', views.airline_delete, name='airline_delete'),
    
    # Airports
    path('airports/', views.airport_list, name='airport_list'),
    path('airports/create/', views.airport_create, name='airport_create'),
    path('airports/<int:pk>/update/', views.airport_update, name='airport_update'),
    path('airports/<int:pk>/delete/', views.airport_delete, name='airport_delete'),
    
    # Search
    path('search/', views.search_flights, name='search_flights'),
]