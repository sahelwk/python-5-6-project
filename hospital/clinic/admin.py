from django.contrib import admin
from .models import Patients, Doctors, Appointments, Medicines, Bills, MedicalRecords

admin.site.register(Patients)
admin.site.register(Doctors)
admin.site.register(Appointments)
admin.site.register(Medicines)
admin.site.register(Bills)
admin.site.register(MedicalRecords)
