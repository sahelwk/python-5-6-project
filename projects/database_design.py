# HOSPITAL MANAGEMENT SYSTEM
# DATABASE DESIGN
# ==========================================

# Total Tables: 9

# ==========================================
# 1. PATIENTS TABLE
# ==========================================

# patient_id       INTEGER PRIMARY KEY
# name             VARCHAR(100)
# age              INTEGER
# gender           VARCHAR(10)
# phone_number     VARCHAR(20)
# address          VARCHAR(255)


# ==========================================
# 2. DOCTORS TABLE
# ==========================================

# doctor_id        INTEGER PRIMARY KEY
# name             VARCHAR(100)
# specialization   VARCHAR(100)
# phone_number     VARCHAR(20)
# working_hours    VARCHAR(100)


# ==========================================
# 3. APPOINTMENTS TABLE
# ==========================================

# appointment_id   INTEGER PRIMARY KEY
# patient_id       INTEGER FOREIGN KEY
# doctor_id        INTEGER FOREIGN KEY
# appointment_date DATE
# appointment_time TIME
# status           VARCHAR(20)

# Foreign Keys:
# patient_id REFERENCES Patients(patient_id)
# doctor_id REFERENCES Doctors(doctor_id)


# ==========================================
# 4. MEDICAL RECORDS TABLE
# ==========================================

# record_id        INTEGER PRIMARY KEY
# patient_id       INTEGER FOREIGN KEY
# doctor_id        INTEGER FOREIGN KEY
# diagnosis        TEXT
# treatment_notes  TEXT
# record_date      DATE

# Foreign Keys:
# patient_id REFERENCES Patients(patient_id)
# doctor_id REFERENCES Doctors(doctor_id)


# ==========================================
# 5. BILLS TABLE
# ==========================================

# bill_id           INTEGER PRIMARY KEY
# patient_id        INTEGER FOREIGN KEY
# consultation_fee  DECIMAL(10,2)
# service_charge    DECIMAL(10,2)
# total_amount      DECIMAL(10,2)
# payment_status    VARCHAR(20)
# bill_date         DATE

# Foreign Key:
# patient_id REFERENCES Patients(patient_id)


# ==========================================
# 6. MEDICINES TABLE
# ==========================================

# medicine_id      INTEGER PRIMARY KEY
# medicine_name    VARCHAR(100)
# category         VARCHAR(100)
# quantity         INTEGER
# price            DECIMAL(10,2)
# expiration_date  DATE


# ==========================================
# 7. MEDICINE SALES TABLE
# ==========================================

# sale_id          INTEGER PRIMARY KEY
# patient_id       INTEGER FOREIGN KEY
# sale_date        DATE
# total_amount     DECIMAL(10,2)

# Foreign Key:
# patient_id REFERENCES Patients(patient_id)


# ==========================================
# 8. SALE DETAILS TABLE
# ==========================================

# sale_detail_id   INTEGER PRIMARY KEY
# sale_id          INTEGER FOREIGN KEY
# medicine_id      INTEGER FOREIGN KEY
# quantity_sold    INTEGER
# unit_price       DECIMAL(10,2)
# subtotal         DECIMAL(10,2)

# Foreign Keys:
# sale_id REFERENCES Medicine_Sales(sale_id)
# medicine_id REFERENCES Medicines(medicine_id)


# ==========================================
# 9. REPORTS
# ==========================================

# Reports will be generated using SQL queries.
# No separate table is required.

# 1. Total number of patients
# 2. Total number of doctors
# 3. Total appointments
# 4. Total revenue
# 5. Available medicines
# 6. Low stock medicines


# ==========================================
# DATABASE RELATIONSHIPS
# ==========================================

# Patients 1 -------- Many Appointments
# Doctors  1 -------- Many Appointments

# Patients 1 -------- Many Medical Records
# Doctors  1 -------- Many Medical Records

# Patients 1 -------- Many Bills

# Patients 1 -------- Many Medicine Sales
# Medicine Sales 1 -- Many Sale Details
# Medicines 1 ------- Many Sale Details

# ==========================================
# END OF DATABASE DESIGN
# ==========================================