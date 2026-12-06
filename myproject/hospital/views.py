from django.shortcuts import render

from .models import Doctors, Patients


def index(request):
    patients = Patients.objects.all()
    doctors = Doctors.objects.all()
    context = {
        "patients": patients,
        "doctors": doctors,
    }
    return render(request, "hospital/index.html", context)
