from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('patients/', views.patients, name='patients'),
    path('doctors/', views.doctors, name='doctors'),
    path('appointments/', views.appointments, name='appointments'),
    path('medical-records/', views.medical_records, name='medical_records'),
    path('bills/', views.bills, name='bills'),
    path('medicines/', views.medicines, name='medicines'),
    path('medicine-sales/', views.medicine_sales, name='medicine_sales'),
    path('departments/', views.departments, name='departments'),
    path('sale-details/', views.sale_details, name='sale_details'),
]