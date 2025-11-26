from django.urls import path
from .views import *

urlpatterns = [
    path('home/', home, name='home'),   # FIXED ✔
    path('add/', add_pet, name='add_pet'),
    path('detail/<int:pet_id>/', pet_detail, name='pet_detail'),
]
