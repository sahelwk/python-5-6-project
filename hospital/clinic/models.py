from django.db import models


class Patients(models.Model):
    patient_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    age = models.IntegerField(blank=True, null=True)
    gender = models.CharField(max_length=6, blank=True, null=True)
    phone_number = models.CharField(max_length=20, blank=True, null=True)
    address = models.CharField(max_length=255, blank=True, null=True)

    class Meta:
        managed = False
        db_table = "patients"

    def __str__(self):
        return self.name


class Doctors(models.Model):
    doctor_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    specialization = models.CharField(max_length=100, blank=True, null=True)
    phone_number = models.CharField(max_length=20, blank=True, null=True)

    class Meta:
        managed = False
        db_table = "doctors"

    def __str__(self):
        return f"{self.name} ({self.specialization})"


class Appointments(models.Model):
    appointment_id = models.AutoField(primary_key=True)
    patient = models.ForeignKey(Patients, models.CASCADE, blank=True, null=True)
    doctor = models.ForeignKey(Doctors, models.CASCADE, blank=True, null=True)
    appointment_date = models.DateField()
    appointment_time = models.TimeField()
    status = models.CharField(max_length=9, blank=True, null=True)

    class Meta:
        managed = False
        db_table = "appointments"

    def __str__(self):
        return f"Appointment #{self.appointment_id} - {self.patient}"


class Bills(models.Model):
    bill_id = models.AutoField(primary_key=True)
    patient = models.ForeignKey(Patients, models.CASCADE, blank=True, null=True)
    consultation_fee = models.DecimalField(
        max_digits=10, decimal_places=2, blank=True, null=True
    )
    service_charge = models.DecimalField(
        max_digits=10, decimal_places=2, blank=True, null=True
    )
    payment_status = models.CharField(max_length=7, blank=True, null=True)
    bill_date = models.DateField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = "bills"

    @property
    def total_amount(self):
        return (self.consultation_fee or 0) + (self.service_charge or 0)

    def __str__(self):
        return f"Bill #{self.bill_id} - {self.patient}"


class DoctorSchedules(models.Model):
    schedule_id = models.AutoField(primary_key=True)
    doctor = models.ForeignKey(Doctors, models.CASCADE, blank=True, null=True)
    working_day = models.CharField(max_length=15, blank=True, null=True)
    start_time = models.TimeField(blank=True, null=True)
    end_time = models.TimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = "doctor_schedules"


class MedicalRecords(models.Model):
    record_id = models.AutoField(primary_key=True)
    patient = models.ForeignKey(Patients, models.CASCADE, blank=True, null=True)
    doctor = models.ForeignKey(Doctors, models.CASCADE, blank=True, null=True)
    diagnosis = models.TextField(blank=True, null=True)
    treatment_notes = models.TextField(blank=True, null=True)
    record_date = models.DateField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = "medical_records"


class Medicines(models.Model):
    medicine_id = models.AutoField(primary_key=True)
    medicine_name = models.CharField(max_length=100)
    category = models.CharField(max_length=100, blank=True, null=True)
    quantity = models.IntegerField(blank=True, null=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    expiration_date = models.DateField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = "medicines"

    def __str__(self):
        return self.medicine_name


class MedicineSales(models.Model):
    sale_id = models.AutoField(primary_key=True)
    patient = models.ForeignKey(Patients, models.CASCADE, blank=True, null=True)
    sale_date = models.DateTimeField(blank=True, null=True)
    total_amount = models.DecimalField(
        max_digits=10, decimal_places=2, blank=True, null=True
    )

    class Meta:
        managed = False
        db_table = "medicine_sales"


class MedicineSaleItems(models.Model):
    item_id = models.AutoField(primary_key=True)
    sale = models.ForeignKey(MedicineSales, models.CASCADE, blank=True, null=True)
    medicine = models.ForeignKey(Medicines, models.CASCADE, blank=True, null=True)
    quantity = models.IntegerField()
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        managed = False
        db_table = "medicine_sale_items"
