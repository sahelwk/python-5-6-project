import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

DATABASE_PATH = BASE_DIR / "database" / "hospital.db"

connection = sqlite3.connect(DATABASE_PATH)

connection.execute("PRAGMA foreign_keys = ON")

cursor = connection.cursor()

print("Database Connected Successfully!")

print(connection.execute("SELECT 1").fetchone())


#creating patients table 

cursor.execute("""
CREATE TABLE IF NOT EXISTS Patients (

    patient_id INTEGER PRIMARY KEY AUTOINCREMENT,

    name VARCHAR(100),

    age INTEGER,

    gender VARCHAR(10),

    phone_number VARCHAR(20),

    address VARCHAR(255)

)
""")

connection.commit()


cursor.execute("PRAGMA table_info(Patients)")

columns = cursor.fetchall()

for column in columns:
    print(column)


#creating doctors table

cursor.execute("""
CREATE TABLE IF NOT EXISTS Doctors (

    doctor_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR(100),
    specialization VARCHAR(100),
    phone_number VARCHAR(20),
    working_hours VARCHAR(100) 

)
""")

connection.commit()


cursor.execute("PRAGMA table_info(Doctors)")

columns = cursor.fetchall()

for column in columns:
    print(column)


#creating appoinments table

cursor.execute("""
CREATE TABLE IF NOT EXISTS Appointments (

    appointment_id INTEGER PRIMARY KEY AUTOINCREMENT,

    patient_id INTEGER,

    doctor_id INTEGER,

    appointment_date TEXT,

    appointment_time TEXT,

    status VARCHAR(20),

    FOREIGN KEY (patient_id)
    REFERENCES Patients(patient_id),

    FOREIGN KEY (doctor_id)
    REFERENCES Doctors(doctor_id)

)
""")

connection.commit()

print("Appointments Table Created Successfully!")


cursor.execute("PRAGMA foreign_key_list(Appointments)")

foreign_keys = cursor.fetchall()

for key in foreign_keys:
    print(key)



#try:
 #   cursor.execute("""
 #   INSERT INTO Appointments
  #  (patient_id, doctor_id, appointment_date, appointment_time, status)
 #   VALUES (?, ?, ?, ?, ?)
 #   """, (999, 999, "2026-12-04", "10:30", "Pending"))

 #   connection.commit()

#except sqlite3.IntegrityError as e:
#    print("Foreign Key Test Passed!")
#    print("Error:", e)


#creating medical_records rable

cursor.execute("""
CREATE TABLE IF NOT EXISTS Medical_Records (
    record_id INTEGER PRIMARY KEY AUTOINCREMENT,
    patient_id INTEGER,
    doctor_id INTEGER,
    diagnosis TEXT,
    treatment_notes TEXT,
    record_date TEXT,
    FOREIGN KEY (patient_id) REFERENCES Patients(patient_id),
    FOREIGN KEY (doctor_id) REFERENCES Doctors(doctor_id)
)
""")

connection.commit()

print("Medical Records Table Created Successfully!")

cursor.execute("PRAGMA table_info(Medical_Records)")

columns = cursor.fetchall()

for column in columns:
    print(column)


cursor.execute("PRAGMA foreign_key_list(Medical_Records)")

foreign_keys = cursor.fetchall()

for key in foreign_keys:
    print(key)



#creating bills table


cursor.execute("""
CREATE TABLE IF NOT EXISTS Bills (

    bill_id INTEGER PRIMARY KEY AUTOINCREMENT,

    patient_id INTEGER,

    consultation_fee REAL,

    service_charge REAL,

    total_amount REAL,

    payment_status TEXT,

    bill_date TEXT,

    FOREIGN KEY (patient_id)
    REFERENCES Patients(patient_id)

)
""")

connection.commit()

print("Bills Table Created Successfully!")


cursor.execute("PRAGMA table_info(Bills)")

columns = cursor.fetchall()

for column in columns:
    print(column)


cursor.execute("PRAGMA foreign_key_list(Bills)")

foreign_keys = cursor.fetchall()

for key in foreign_keys:
    print(key)


# creating medicines table

cursor.execute("""
CREATE TABLE IF NOT EXISTS Medicines (

    medicine_id INTEGER PRIMARY KEY AUTOINCREMENT,

    medicine_name TEXT,

    category TEXT,

    quantity INTEGER,

    price REAL,

    expiration_date TEXT

)
""")

connection.commit()

print("Medicines Table Created Successfully!")



cursor.execute("PRAGMA table_info(Medicines)")

columns = cursor.fetchall()

for column in columns:
    print(column)



# creating medicine_sales table

cursor.execute("""
CREATE TABLE IF NOT EXISTS Medicine_Sales (

    sale_id INTEGER PRIMARY KEY AUTOINCREMENT,

    patient_id INTEGER,

    sale_date TEXT,

    total_amount REAL,

    FOREIGN KEY (patient_id)
    REFERENCES Patients(patient_id)

)
""")

connection.commit()

print("Medicine Sales Table Created Successfully!")


cursor.execute("PRAGMA table_info(Medicine_Sales)")

columns = cursor.fetchall()

for column in columns:
    print(column)


# creating sale_details table

cursor.execute("""
CREATE TABLE IF NOT EXISTS Sale_Details (

    sale_detail_id INTEGER PRIMARY KEY AUTOINCREMENT,

    sale_id INTEGER,

    medicine_id INTEGER,

    quantity_sold INTEGER,

    unit_price REAL,

    subtotal REAL,

    FOREIGN KEY (sale_id)
    REFERENCES Medicine_Sales(sale_id),

    FOREIGN KEY (medicine_id)
    REFERENCES Medicines(medicine_id)

)
""")

connection.commit()

print("Sale Details Table Created Successfully!")


cursor.execute("PRAGMA table_info(Sale_Details)")

columns = cursor.fetchall()

for column in columns:
    print(column)


cursor.execute("PRAGMA foreign_key_list(Sale_Details)")

foreign_keys = cursor.fetchall()

for key in foreign_keys:
    print(key)


cursor.execute("""
SELECT name FROM sqlite_master
WHERE type = 'table'
AND name NOT LIKE 'sqlite_%'
""")

tables = cursor.fetchall()

print("All Database Tables:")

for table in tables:
    print(table[0])



connection.close()