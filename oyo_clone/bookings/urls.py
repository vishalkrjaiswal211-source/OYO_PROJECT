from django.urls import path
from . import views

urlpatterns = [
    path('book/<int:room_id>/', views.book_room, name='book_room'),
    path('success/<int:booking_id>/', views.booking_success, name='booking_success'),
]
