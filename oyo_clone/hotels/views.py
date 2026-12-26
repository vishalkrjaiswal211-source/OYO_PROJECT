from django.shortcuts import render,get_object_or_404
from .models import Hotels,City,Facility,Room
from datetime import datetime
from django.db.models import Q

# Create your views here.
def home(req):
    cities = City.objects.all()
    data = {
        'cities': cities
    }
    return render(req, "hotels/home.html",data)


def hotels_list(req):
    # 1. Base Query: केवल Active होटलों को लाएँ
    hotels = Hotels.objects.filter(status='Active')

    # 2. Search Bar से सारा डेटा प्राप्त करें (GET Request)
    city_query = req.GET.get('city', '').strip()
    checkin_str = req.GET.get('checkin', '')
    checkout_str = req.GET.get('checkout', '')
    guests_str = req.GET.get('guest', '1')

    # 3. City Search Filter
    if city_query:
        hotels = hotels.filter(city__name__icontains=city_query)

    # 4. Check-in & Check-out Date Filter Logic
    checkin_date = None
    checkout_date = None
    if checkin_str and checkout_str:
        try:
            checkin_date = datetime.strptime(checkin_str, '%Y-%m-%d').date()
            checkout_date = datetime.strptime(checkout_str, '%Y-%m-%d').date()

            # केवल उन होटलों को निकालें जिनके पास उस तारीख में खाली कमरा हो
            # (अगर कमरा booked है तो उसे बाहर करने का लॉजिक)
            hotels = hotels.filter(
                rooms__status='Active'
            ).exclude(
                rooms__booking__checkin_date__lt=checkout_date,
                rooms__booking__checkout_date__gt=checkin_date
            ).distinct()
        except ValueError:
            pass

    # 5. Guests Capacity Filter (कमरे की कैपेसिटी चेक करना)
    if guests_str and guests_str.isdigit():
        guests_count = int(guests_str)
        hotels = hotels.filter(rooms__capacity__gte=guests_count).distinct()

    # 6. Sidebar Filters (Property Type, Price Range, Facilities)
    property_types = req.GET.getlist('property_type')
    if property_types:
        hotels = hotels.filter(property_type__in=property_types)

    max_price = req.GET.get('max_price')
    if max_price:
        hotels = hotels.filter(price_per_night__lte=max_price)

    selected_facilities = req.GET.getlist('facilities')
    if selected_facilities:
        for facility_id in selected_facilities:
            hotels = hotels.filter(facilities__id=facility_id)

    # 7. Sorting Logic
    sort_by = req.GET.get('sort_by', '')
    if sort_by == 'price_low':
        hotels = hotels.order_by('price_per_night')
    elif sort_by == 'price_high':
        hotels = hotels.order_by('-price_per_night')
    elif sort_by == 'rating':
        hotels = hotels.order_by('-rating')

    # Context Data
    context = {
        'hotels': hotels,
        'search_city': city_query,
        'checkin': checkin_str,
        'checkout': checkout_str,
        'guests': guests_str,
        'all_facilities': Facility.objects.all(),
        'total_hotels': hotels.count(),
        'selected_property_types': property_types,
        'selected_facilities': [int(f) for f in selected_facilities if f.isdigit()],
        'sort_by': sort_by,
    }

    return render(req, 'hotels/hotels_list.html', context)

def hotels_detail(req,id):
    hotel = get_object_or_404(Hotels,id=id)
    rooms = hotel.rooms.all()
    reviews = hotel.reviews.all()
    return render(req,"hotels/hotels.detail.html",{
        'hotel': hotel,
        'rooms': rooms,
        'reviews': reviews,
    })


def room_detail(req,id):
    room = get_object_or_404(Room, id=id)
    hotel = room.hotel
    data = {
        "hotel": hotel,
        "room": room,
    }
    
    return render(req,"hotels/room.detail.html",data)
