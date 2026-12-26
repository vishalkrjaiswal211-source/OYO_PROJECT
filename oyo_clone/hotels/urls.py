from django.urls  import path
from .import views
from django.conf import settings
from django.conf.urls.static import static
urlpatterns =[
    path('home/',views.home,name='home'),
    path('hotels_list/', views.hotels_list, name='hotels_list'),
    path("hotels_detail/<int:id>/",views.hotels_detail,name="hotels_detail"),
    path("room_detail/<int:id>/",views.room_detail,name="room_detail")
]


urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)