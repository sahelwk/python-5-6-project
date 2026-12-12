from django import forms
from django.contrib.auth.models import User
from .models import (
    Appointments,
    Bills,
    DoctorSchedules,
    Doctors,
    MedicalRecords,
    Medicines,
    Patients,
)


class PatientForm(forms.ModelForm):
    GENDER_CHOICES = [
        ("", "-- Select Gender --"),
        ("Male", "Male"),
        ("Female", "Female"),
    ]
    gender = forms.ChoiceField(choices=GENDER_CHOICES, required=True)

    class Meta:
        model = Patients
        fields = ["name", "age", "gender", "phone_number", "address"]
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "Enter patient full name"}),
            "age": forms.NumberInput(attrs={"min": 0, "max": 130, "placeholder": "Age"}),
            "phone_number": forms.TextInput(attrs={"placeholder": "Phone number"}),
            "address": forms.TextInput(attrs={"placeholder": "Home address"}),
        }


class DoctorForm(forms.ModelForm):
    class Meta:
        model = Doctors
        fields = ["name", "specialization", "phone_number"]
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "Doctor full name"}),
            "specialization": forms.TextInput(attrs={"placeholder": "e.g., Cardiology, Pediatrics"}),
            "phone_number": forms.TextInput(attrs={"placeholder": "Phone number"}),
        }


class DoctorScheduleForm(forms.ModelForm):
    DAY_CHOICES = [
        ("Saturday", "Saturday"),
        ("Sunday", "Sunday"),
        ("Monday", "Monday"),
        ("Tuesday", "Tuesday"),
        ("Wednesday", "Wednesday"),
        ("Thursday", "Thursday"),
        ("Friday", "Friday"),
    ]
    working_day = forms.ChoiceField(choices=DAY_CHOICES)

    class Meta:
        model = DoctorSchedules
        fields = ["doctor", "working_day", "start_time", "end_time"]
        widgets = {
            "start_time": forms.TimeInput(attrs={"type": "time"}),
            "end_time": forms.TimeInput(attrs={"type": "time"}),
        }


class AppointmentForm(forms.ModelForm):
    STATUS_CHOICES = [
        ("Scheduled", "Scheduled"),
        ("Completed", "Completed"),
        ("Cancelled", "Cancelled"),
    ]
    status = forms.ChoiceField(choices=STATUS_CHOICES)

    class Meta:
        model = Appointments
        fields = [
            "patient",
            "doctor",
            "appointment_date",
            "appointment_time",
            "status",
        ]
        widgets = {
            "appointment_date": forms.DateInput(attrs={"type": "date"}),
            "appointment_time": forms.TimeInput(attrs={"type": "time"}),
        }


class MedicineForm(forms.ModelForm):
    class Meta:
        model = Medicines
        fields = [
            "medicine_name",
            "category",
            "quantity",
            "price",
            "expiration_date",
        ]
        widgets = {
            "expiration_date": forms.DateInput(attrs={"type": "date"}),
        }


class BillForm(forms.ModelForm):
    PAYMENT_CHOICES = [
        ("Unpaid", "Unpaid"),
        ("Paid", "Paid"),
        ("Pending", "Pending"),
    ]
    payment_status = forms.ChoiceField(choices=PAYMENT_CHOICES)

    class Meta:
        model = Bills
        fields = [
            "patient",
            "consultation_fee",
            "service_charge",
            "payment_status",
            "bill_date",
        ]
        widgets = {
            "bill_date": forms.DateInput(attrs={"type": "date"}),
        }


class PrescriptionForm(forms.ModelForm):
    select_medicine = forms.ModelChoiceField(
        queryset=Medicines.objects.all(),
        required=False,
        label="Quick-Add Medicine from Inventory",
        empty_label="-- Choose a medicine (optional) --",
    )

    class Meta:
        model = MedicalRecords
        fields = ["patient", "doctor", "record_date", "diagnosis", "treatment_notes"]
        widgets = {
            "record_date": forms.DateInput(attrs={"type": "date"}),
            "diagnosis": forms.Textarea(
                attrs={"rows": 2, "placeholder": "Enter diagnosis..."}
            ),
            "treatment_notes": forms.Textarea(
                attrs={
                    "rows": 5,
                    "placeholder": "Rx: Medicine name, dosage, frequency, duration...",
                }
            ),
        }
        labels = {
            "treatment_notes": "Rx / Prescribed Medications & Instructions",
        }


class CustomUserCreateForm(forms.ModelForm):
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={"placeholder": "Enter password"})
    )
    confirm_password = forms.CharField(
        widget=forms.PasswordInput(attrs={"placeholder": "Confirm password"})
    )
    is_staff = forms.BooleanField(
        required=False,
        initial=True,
        label="Staff Access (Can access system & admin)",
    )
    is_superuser = forms.BooleanField(
        required=False,
        initial=False,
        label="Superuser (Full admin privileges)",
    )

    class Meta:
        model = User
        fields = [
            "username",
            "first_name",
            "last_name",
            "email",
            "is_staff",
            "is_superuser",
        ]

    def clean(self):
        cleaned_data = super().clean()
        pw = cleaned_data.get("password")
        cpw = cleaned_data.get("confirm_password")
        if pw and cpw and pw != cpw:
            self.add_error("confirm_password", "Passwords do not match.")
        return cleaned_data

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data["password"])
        if commit:
            user.save()
        return user
