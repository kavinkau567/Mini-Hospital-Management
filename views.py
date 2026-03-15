
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from datetime import date
from .models import Availability, Booking

@login_required
def doctor_dashboard(request):
    if request.method == "POST":
        Availability.objects.create(
            doctor=request.user,
            date=request.POST['date'],
            start_time=request.POST['start'],
            end_time=request.POST['end']
        )
    slots = Availability.objects.filter(doctor=request.user)
    return render(request,'doctor_dashboard.html',{'slots':slots})

@login_required
def patient_dashboard(request):
    slots = Availability.objects.filter(is_booked=False,date__gte=date.today())
    return render(request,'patient_dashboard.html',{'slots':slots})

@login_required
def book_slot(request,slot_id):
    slot = Availability.objects.get(id=slot_id)
    if slot.is_booked:
        return redirect('patient_dashboard')
    Booking.objects.create(patient=request.user,slot=slot)
    slot.is_booked = True
    slot.save()
    return redirect('patient_dashboard')
