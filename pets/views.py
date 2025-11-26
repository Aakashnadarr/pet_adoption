# pets/views.py
from django.shortcuts import render, redirect, get_object_or_404
from .models import Pet


def home(request):
    if not request.user.is_authenticated:
        return redirect('login')

    pets = Pet.objects.filter(status='Available')
    return render(request, 'pets/home.html', {'pets': pets})


def add_pet(request):
    if request.method =="POST":
        category=request.POST.get("category")
        breed=request.POST.get("breed")
        age=request.POST.get("age")
        gender=request.POST.get("gender")
        description=request.POST.get("description") 
        city=request.POST.get("city")
        state=request.POST.get("state")
        pincode=request.POST.get("pin_code")
        pet_image=request.FILES.get("pet_image")

        pet=Pet.objects.create(
            category=category,
            breed=breed,
            age=age,
            gender=gender,
            description=description,
            city=city,
            state=state,
            pin_code=pincode,
            pet_image=pet_image,
            added_by=request.user

        )
        pet.save()
        return redirect('home')

    
    return render(request, 'pets/add_pet.html')

def pet_detail(request, pet_id):
    pet = get_object_or_404(Pet, id=pet_id)
    return render(request, 'pets/pet_detail.html', {'pet': pet})