from datetime import date

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from hotels.models import Room
from .models import Booking


@login_required(login_url='login')
def book_room(request, room_id):
    room = get_object_or_404(Room, id=room_id)

    if request.method == 'POST':
        checkin = request.POST.get('checkin')
        checkout = request.POST.get('checkout')
        guest_count = request.POST.get('guest_count', '1')

        try:
            checkin_date = date.fromisoformat(checkin)
            checkout_date = date.fromisoformat(checkout)
        except ValueError:
            messages.error(request, 'Please enter valid check-in and check-out dates.')
            return render(request, 'bookings/book_room.html', {
                'room': room,
                'hotel': room.hotel,
                'min_date': date.today().isoformat(),
            })

        if checkout_date <= checkin_date:
            messages.error(request, 'Check-out date must be after check-in date.')
            return render(request, 'bookings/book_room.html', {
                'room': room,
                'hotel': room.hotel,
                'min_date': date.today().isoformat(),
            })

        if not guest_count.isdigit() or int(guest_count) < 1:
            messages.error(request, 'Please enter a valid guest count.')
            return render(request, 'bookings/book_room.html', {
                'room': room,
                'hotel': room.hotel,
                'min_date': date.today().isoformat(),
            })

        guest_total = int(guest_count)
        if guest_total > room.capacity:
            messages.error(request, f'This room can accommodate up to {room.capacity} guest(s).')
            return render(request, 'bookings/book_room.html', {
                'room': room,
                'hotel': room.hotel,
                'min_date': date.today().isoformat(),
                'checkin': checkin,
                'checkout': checkout,
                'guest_count': guest_total,
            })

        nights = (checkout_date - checkin_date).days
        total_price = room.price * nights

        booking = Booking.objects.create(
            user=request.user,
            room=room,
            hotel=room.hotel,
            checkin_date=checkin_date,
            checkout_date=checkout_date,
            guest_count=guest_total,
            total_price=total_price,
            status='Confirmed',
        )

        messages.success(request, 'Room booked successfully!')
        return redirect('booking_success', booking_id=booking.id)

    return render(request, 'bookings/book_room.html', {
        'room': room,
        'hotel': room.hotel,
        'min_date': date.today().isoformat(),
    })


@login_required(login_url='login')
def booking_success(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id, user=request.user)
    return render(request, 'bookings/booking_success.html', {
        'booking': booking,
        'room': booking.room,
        'hotel': booking.hotel,
    })
