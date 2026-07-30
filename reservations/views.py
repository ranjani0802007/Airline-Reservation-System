from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth import login, logout, authenticate
from django.core.paginator import Paginator
from django.db.models import Q
from .models import Flight, Booking, Passenger, Airline, Airport
from .forms import *
import uuid
from datetime import datetime

# Authentication Views
def register(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Registration successful!')
            return redirect('home')
    else:
        form = UserRegisterForm()
    return render(request, 'reservations/register.html', {'form': form})

def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {user.username}!')
            return redirect('home')
        else:
            messages.error(request, 'Invalid username or password')
    return render(request, 'reservations/login.html')

def user_logout(request):
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('login')

# Home Page
def home(request):
    flights = Flight.objects.filter(available_seats__gt=0).order_by('-departure_time')[:6]
    return render(request, 'reservations/home.html', {'flights': flights})

# Flight CRUD
@login_required
def flight_list(request):
    flights = Flight.objects.all().order_by('-departure_time')
    paginator = Paginator(flights, 10)
    page = request.GET.get('page')
    flights = paginator.get_page(page)
    return render(request, 'reservations/flight_list.html', {'flights': flights})

@login_required
def flight_create(request):
    if request.method == 'POST':
        form = FlightForm(request.POST)
        if form.is_valid():
            flight = form.save()
            messages.success(request, f'Flight {flight.flight_number} created successfully!')
            return redirect('flight_list')
    else:
        form = FlightForm()
    return render(request, 'reservations/flight_form.html', {'form': form, 'title': 'Create Flight'})

@login_required
def flight_update(request, pk):
    flight = get_object_or_404(Flight, pk=pk)
    if request.method == 'POST':
        form = FlightForm(request.POST, instance=flight)
        if form.is_valid():
            form.save()
            messages.success(request, f'Flight {flight.flight_number} updated successfully!')
            return redirect('flight_list')
    else:
        form = FlightForm(instance=flight)
    return render(request, 'reservations/flight_form.html', {'form': form, 'title': 'Update Flight'})

@login_required
def flight_delete(request, pk):
    flight = get_object_or_404(Flight, pk=pk)
    if request.method == 'POST':
        flight_number = flight.flight_number
        flight.delete()
        messages.success(request, f'Flight {flight_number} deleted successfully!')
        return redirect('flight_list')
    return render(request, 'reservations/flight_confirm_delete.html', {'flight': flight})

# Booking CRUD
@login_required
def booking_list(request):
    bookings = Booking.objects.filter(user=request.user).order_by('-booking_date')
    return render(request, 'reservations/booking_list.html', {'bookings': bookings})

@login_required
def booking_create(request):
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.user = request.user
            booking.booking_reference = f"BK{uuid.uuid4().hex[:8].upper()}"
            flight = booking.flight
            booking.total_price = flight.price * booking.number_of_seats
            booking.status = 'confirmed'
            
            flight.available_seats -= booking.number_of_seats
            flight.save()
            
            booking.save()
            messages.success(request, f'Booking {booking.booking_reference} created!')
            return redirect('add_passenger', booking_id=booking.id)
    else:
        form = BookingForm()
    return render(request, 'reservations/booking_form.html', {'form': form, 'title': 'Create Booking'})

@login_required
def booking_update(request, pk):
    booking = get_object_or_404(Booking, pk=pk, user=request.user)
    if request.method == 'POST':
        form = BookingForm(request.POST, instance=booking)
        if form.is_valid():
            form.save()
            messages.success(request, f'Booking {booking.booking_reference} updated!')
            return redirect('booking_list')
    else:
        form = BookingForm(instance=booking)
    return render(request, 'reservations/booking_form.html', {'form': form, 'title': 'Update Booking'})

@login_required
def booking_delete(request, pk):
    booking = get_object_or_404(Booking, pk=pk, user=request.user)
    if request.method == 'POST':
        flight = booking.flight
        flight.available_seats += booking.number_of_seats
        flight.save()
        booking_reference = booking.booking_reference
        booking.delete()
        messages.success(request, f'Booking {booking_reference} cancelled!')
        return redirect('booking_list')
    return render(request, 'reservations/booking_confirm_delete.html', {'booking': booking})

@login_required
def booking_detail(request, pk):
    booking = get_object_or_404(Booking, pk=pk, user=request.user)
    return render(request, 'reservations/booking_detail.html', {'booking': booking})

@login_required
def add_passenger(request, booking_id):
    booking = get_object_or_404(Booking, pk=booking_id, user=request.user)
    
    if booking.passengers.count() >= booking.number_of_seats:
        messages.warning(request, 'All passengers added.')
        return redirect('booking_detail', pk=booking.id)
    
    if request.method == 'POST':
        form = PassengerForm(request.POST)
        if form.is_valid():
            passenger = form.save(commit=False)
            passenger.booking = booking
            passenger.save()
            messages.success(request, f'Passenger {passenger.first_name} added!')
            return redirect('add_passenger', booking_id=booking.id)
    else:
        form = PassengerForm()
    
    return render(request, 'reservations/passenger_form.html', {
        'form': form,
        'booking': booking,
        'passengers_added': booking.passengers.count(),
        'total_passengers': booking.number_of_seats,
    })

# Airline CRUD
@login_required
def airline_list(request):
    airlines = Airline.objects.all()
    return render(request, 'reservations/airline_list.html', {'airlines': airlines})

@login_required
def airline_create(request):
    if request.method == 'POST':
        form = AirlineForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Airline created successfully!')
            return redirect('airline_list')
    else:
        form = AirlineForm()
    return render(request, 'reservations/airline_form.html', {'form': form, 'title': 'Create Airline'})

@login_required
def airline_update(request, pk):
    airline = get_object_or_404(Airline, pk=pk)
    if request.method == 'POST':
        form = AirlineForm(request.POST, instance=airline)
        if form.is_valid():
            form.save()
            messages.success(request, 'Airline updated successfully!')
            return redirect('airline_list')
    else:
        form = AirlineForm(instance=airline)
    return render(request, 'reservations/airline_form.html', {'form': form, 'title': 'Update Airline'})

@login_required
def airline_delete(request, pk):
    airline = get_object_or_404(Airline, pk=pk)
    if request.method == 'POST':
        airline.delete()
        messages.success(request, 'Airline deleted successfully!')
        return redirect('airline_list')
    return render(request, 'reservations/airline_confirm_delete.html', {'airline': airline})

# Airport CRUD
@login_required
def airport_list(request):
    airports = Airport.objects.all()
    return render(request, 'reservations/airport_list.html', {'airports': airports})

@login_required
def airport_create(request):
    if request.method == 'POST':
        form = AirportForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Airport created successfully!')
            return redirect('airport_list')
    else:
        form = AirportForm()
    return render(request, 'reservations/airport_form.html', {'form': form, 'title': 'Create Airport'})

@login_required
def airport_update(request, pk):
    airport = get_object_or_404(Airport, pk=pk)
    if request.method == 'POST':
        form = AirportForm(request.POST, instance=airport)
        if form.is_valid():
            form.save()
            messages.success(request, 'Airport updated successfully!')
            return redirect('airport_list')
    else:
        form = AirportForm(instance=airport)
    return render(request, 'reservations/airport_form.html', {'form': form, 'title': 'Update Airport'})

@login_required
def airport_delete(request, pk):
    airport = get_object_or_404(Airport, pk=pk)
    if request.method == 'POST':
        airport.delete()
        messages.success(request, 'Airport deleted successfully!')
        return redirect('airport_list')
    return render(request, 'reservations/airport_confirm_delete.html', {'airport': airport})

# Search
def search_flights(request):
    flights = Flight.objects.filter(available_seats__gt=0)
    
    origin = request.GET.get('origin')
    destination = request.GET.get('destination')
    date = request.GET.get('date')
    
    if origin:
        flights = flights.filter(Q(origin__code__icontains=origin) | Q(origin__city__icontains=origin))
    if destination:
        flights = flights.filter(Q(destination__code__icontains=destination) | Q(destination__city__icontains=destination))
    if date:
        try:
            flight_date = datetime.strptime(date, '%Y-%m-%d').date()
            flights = flights.filter(departure_time__date=flight_date)
        except ValueError:
            pass
    
    return render(request, 'reservations/search_results.html', {'flights': flights})