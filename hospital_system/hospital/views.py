from django.shortcuts import render

from .models import (
    Patients,
    Doctors,
    Appointments,
    MedicalRecords,
    Bills,
    Medicines,
    MedicineSales,
    SaleDetails,
    Departments
)


def home(request):

    context = {
        'patients_count': Patients.objects.count(),
        'doctors_count': Doctors.objects.count(),
        'appointments_count': Appointments.objects.count(),
        'medicines_count': Medicines.objects.count(),
    }

    return render(request, 'hospital/base.html', context)


def patients(request):
    data = Patients.objects.all()
    return render(request, 'hospital/patients.html', {'patients': data})


def doctors(request):
    data = Doctors.objects.all()
    return render(request, 'hospital/doctors.html', {'doctors': data})


def appointments(request):
    data = Appointments.objects.select_related('patient', 'doctor').all()
    return render(request, 'hospital/appointments.html', {'appointments': data})


def medical_records(request):
    data = MedicalRecords.objects.select_related('patient', 'doctor').all()
    return render(request, 'hospital/medical_records.html', {'records': data})


def bills(request):
    data = Bills.objects.select_related('patient').all()
    return render(request, 'hospital/bills.html', {'bills': data})


def medicines(request):
    data = Medicines.objects.all()
    return render(request, 'hospital/medicines.html', {'medicines': data})


def medicine_sales(request):
    data = MedicineSales.objects.select_related('patient').all()
    return render(request, 'hospital/medicine_sales.html', {'sales': data})


def departments(request):
    data = Departments.objects.all()
    return render(request, 'hospital/departments.html', {'departments': data})


def sale_details(request):
    data = SaleDetails.objects.select_related('sale', 'medicine').all()
    return render(request, 'hospital/sale_details.html', {
        'details': data
    })