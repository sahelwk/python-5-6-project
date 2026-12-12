from django.urls import path
from . import views

urlpatterns = [
    path("", views.dashboard, name="dashboard"),

    # Master Cardex
    path("cardex/", views.cardex_hub, name="cardex_hub"),
    path("cardex/export/", views.cardex_export, name="cardex_export"),
    path("cardex/patient/<int:pk>/", views.patient_cardex_detail, name="patient_cardex_detail"),

    # Patients
    path("patients/", views.patient_list, name="patient_list"),
    path("patients/export/", views.patient_export_csv, name="patient_export_csv"),
    path("patients/add/", views.patient_create, name="patient_create"),
    path("patients/<int:pk>/edit/", views.patient_update, name="patient_update"),
    path("patients/<int:pk>/delete/", views.patient_delete, name="patient_delete"),

    # Doctors
    path("doctors/", views.doctor_list, name="doctor_list"),
    path("doctors/add/", views.doctor_create, name="doctor_create"),
    path("doctors/<int:pk>/edit/", views.doctor_update, name="doctor_update"),
    path("doctors/<int:pk>/delete/", views.doctor_delete, name="doctor_delete"),

    # Doctor Schedules
    path("schedules/", views.schedule_list, name="schedule_list"),
    path("schedules/add/", views.schedule_create, name="schedule_create"),
    path("schedules/<int:pk>/edit/", views.schedule_update, name="schedule_update"),
    path("schedules/<int:pk>/delete/", views.schedule_delete, name="schedule_delete"),

    # Appointments
    path("appointments/", views.appointment_list, name="appointment_list"),
    path("appointments/add/", views.appointment_create, name="appointment_create"),
    path("appointments/<int:pk>/edit/", views.appointment_update, name="appointment_update"),
    path("appointments/<int:pk>/delete/", views.appointment_delete, name="appointment_delete"),

    # Medicines
    path("medicines/", views.medicine_list, name="medicine_list"),
    path("medicines/add/", views.medicine_create, name="medicine_create"),
    path("medicines/<int:pk>/edit/", views.medicine_update, name="medicine_update"),
    path("medicines/<int:pk>/delete/", views.medicine_delete, name="medicine_delete"),

    # Bills & Printable Invoices
    path("bills/", views.bill_list, name="bill_list"),
    path("bills/export/", views.bill_export_csv, name="bill_export_csv"),
    path("bills/add/", views.bill_create, name="bill_create"),
    path("bills/<int:pk>/", views.bill_detail, name="bill_detail"),
    path("bills/<int:pk>/edit/", views.bill_update, name="bill_update"),
    path("bills/<int:pk>/delete/", views.bill_delete, name="bill_delete"),

    # Pharmacy POS
    path("pharmacy/", views.pos_list, name="pos_list"),
    path("pharmacy/export/", views.pos_export_csv, name="pos_export_csv"),
    path("pharmacy/new/", views.pos_create, name="pos_create"),
    path("pharmacy/<int:pk>/", views.pos_detail, name="pos_detail"),

    # Rx / Prescriptions
    path("rx/", views.rx_list, name="rx_list"),
    path("rx/new/", views.rx_create, name="rx_create"),
    path("rx/<int:pk>/", views.rx_detail, name="rx_detail"),
    path("rx/<int:pk>/delete/", views.rx_delete, name="rx_delete"),

    # Custom User Management
    path("users/", views.user_list, name="user_list"),
    path("users/add/", views.user_create, name="user_create"),
    path("users/<int:pk>/delete/", views.user_delete, name="user_delete"),
]
