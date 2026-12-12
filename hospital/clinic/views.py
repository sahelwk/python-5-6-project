import csv
from datetime import date, timedelta
from decimal import Decimal
from django.contrib import messages
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.models import User
from django.db import transaction
from django.db.models import DecimalField, ExpressionWrapper, F, Q, Sum
from django.db.models.functions import Coalesce
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from .forms import (
    AppointmentForm,
    BillForm,
    CustomUserCreateForm,
    DoctorForm,
    DoctorScheduleForm,
    MedicineForm,
    PatientForm,
    PrescriptionForm,
)
from .models import (
    Appointments,
    Bills,
    DoctorSchedules,
    Doctors,
    MedicalRecords,
    MedicineSaleItems,
    MedicineSales,
    Medicines,
    Patients,
)


def _id_query(q, *id_fields):
    """Build a Q filter matching an ID number (supports '12' or '#12')."""
    clean_q = q.lstrip("#").strip()
    if clean_q.isdigit():
        num = int(clean_q)
        query = Q()
        for field in id_fields:
            query |= Q(**{field: num})
        return query
    return Q()


def _is_paid_status(status):
    return (status or "").strip().lower() == "paid"


def _bill_amount(bill):
    return (bill.consultation_fee or Decimal("0.00")) + (bill.service_charge or Decimal("0.00"))


# ================= DASHBOARD =================
@login_required
def dashboard(request):
    q = request.GET.get("q", "").strip()
    today = date.today()
    expiry_threshold = today + timedelta(days=30)

    appointments = Appointments.objects.select_related("patient", "doctor").order_by(
        "-appointment_date", "-appointment_time"
    )
    if q:
        appointments = appointments.filter(
            Q(patient__name__icontains=q)
            | Q(doctor__name__icontains=q)
            | Q(status__icontains=q)
            | _id_query(q, "appointment_id", "patient__patient_id", "doctor__doctor_id")
        )

    pharmacy_revenue = MedicineSales.objects.aggregate(
        total=Coalesce(Sum("total_amount"), Decimal("0.00"))
    )["total"]
    pharmacy_sales_count = MedicineSales.objects.count()

    # Calculate unpaid/pending bills reliably regardless of case, whitespace, or NULL payment_status
    unpaid_bills = [b for b in Bills.objects.all() if not _is_paid_status(b.payment_status)]
    unpaid_bills_count = len(unpaid_bills)
    unpaid_balance = sum((_bill_amount(b) for b in unpaid_bills), Decimal("0.00"))

    low_stock_medicines = Medicines.objects.filter(quantity__lte=10).order_by("quantity")
    low_stock_count = low_stock_medicines.count()

    expiring_medicines = Medicines.objects.filter(
        expiration_date__isnull=False, expiration_date__lte=expiry_threshold
    ).order_by("expiration_date")
    expiring_count = expiring_medicines.count()

    context = {
        "patients_count": Patients.objects.count(),
        "doctors_count": Doctors.objects.count(),
        "appointments_count": Appointments.objects.count(),
        "medicines_count": Medicines.objects.count(),
        "bills_count": Bills.objects.count(),
        "pharmacy_revenue": pharmacy_revenue,
        "pharmacy_sales_count": pharmacy_sales_count,
        "unpaid_balance": unpaid_balance,
        "unpaid_bills_count": unpaid_bills_count,
        "low_stock_medicines": low_stock_medicines,
        "low_stock_count": low_stock_count,
        "expiring_medicines": expiring_medicines,
        "expiring_count": expiring_count,
        "today": today,
        "appointments": appointments[:15],
        "q": q,
    }
    return render(request, "dashboard.html", context)


# ================= MASTER CARDEX ENGINE =================
def _build_cardex_dataset(request):
    mode = request.GET.get("mode", "patients")
    q = request.GET.get("q", "").strip()
    status_filter = request.GET.get("status", "").strip()
    date_from = request.GET.get("date_from", "").strip()
    date_to = request.GET.get("date_to", "").strip()
    sort_by = request.GET.get("sort_by", "").strip()
    sort_dir = request.GET.get("sort_dir", "desc").strip()

    columns = []
    rows = []
    status_options = []
    totals = {}

    if mode == "patients":
        title = "Patient Master Clinical & Financial Cardex"
        columns = [
            {"key": "id", "label": "Patient ID", "numeric": False},
            {"key": "name", "label": "Patient Name", "numeric": False},
            {"key": "age_gender", "label": "Age / Gender", "numeric": False},
            {"key": "phone", "label": "Phone", "numeric": False},
            {"key": "visits", "label": "Appointments", "numeric": True},
            {"key": "last_dx", "label": "Latest Diagnosis", "numeric": False},
            {"key": "last_rx", "label": "Latest Rx Plan", "numeric": False},
            {"key": "billed", "label": "Total Billed", "numeric": True},
            {"key": "unpaid", "label": "Unpaid Balance", "numeric": True},
            {"key": "rx_spend", "label": "Pharmacy Spend", "numeric": True},
            {"key": "grand_total", "label": "Total Account Value", "numeric": True},
        ]
        status_options = ["Male", "Female", "Has Unpaid Balance"]

        qs = Patients.objects.all().order_by("-patient_id")
        if q:
            qs = qs.filter(
                Q(name__icontains=q)
                | Q(phone_number__icontains=q)
                | Q(address__icontains=q)
                | _id_query(q, "patient_id")
            )
        if status_filter in ["Male", "Female"]:
            qs = qs.filter(gender__iexact=status_filter)

        for p in qs:
            visits = Appointments.objects.filter(patient=p).count()
            latest_rec = MedicalRecords.objects.filter(patient=p).order_by("-record_id").first()
            p_bills = list(Bills.objects.filter(patient=p))
            billed = sum((_bill_amount(b) for b in p_bills), Decimal("0.00"))
            unpaid = sum((_bill_amount(b) for b in p_bills if not _is_paid_status(b.payment_status)), Decimal("0.00"))
            rx_spend = MedicineSales.objects.filter(patient=p).aggregate(
                t=Coalesce(Sum("total_amount"), Decimal("0.00"))
            )["t"]
            grand_total = billed + rx_spend

            if status_filter == "Has Unpaid Balance" and unpaid <= 0:
                continue

            rows.append({
                "pk": p.patient_id,
                "id": f"#{p.patient_id}",
                "name": p.name,
                "age_gender": f"{p.age or '-'} / {p.gender or '-'}",
                "phone": p.phone_number or "-",
                "visits": visits,
                "last_dx": (latest_rec.diagnosis[:45] if latest_rec and latest_rec.diagnosis else "No diagnosis"),
                "last_rx": (latest_rec.treatment_notes[:45] if latest_rec and latest_rec.treatment_notes else "-"),
                "billed": float(billed),
                "unpaid": float(unpaid),
                "rx_spend": float(rx_spend),
                "grand_total": float(grand_total),
            })

        totals = {
            "Records": len(rows),
            "Total Billed": f"{sum(r['billed'] for r in rows):.2f}",
            "Total Unpaid": f"{sum(r['unpaid'] for r in rows):.2f}",
            "Pharmacy Spend": f"{sum(r['rx_spend'] for r in rows):.2f}",
            "Combined Account Value": f"{sum(r['grand_total'] for r in rows):.2f}",
        }

    elif mode == "inventory":
        title = "Pharmacy Inventory & Stock Movement Cardex"
        columns = [
            {"key": "id", "label": "Med ID", "numeric": False},
            {"key": "name", "label": "Medicine Name", "numeric": False},
            {"key": "category", "label": "Category", "numeric": False},
            {"key": "unit_price", "label": "Unit Price", "numeric": True},
            {"key": "sold_qty", "label": "Units Issued (Sold)", "numeric": True},
            {"key": "stock_bal", "label": "Current Stock Balance", "numeric": True},
            {"key": "stock_val", "label": "Inventory Asset Value", "numeric": True},
            {"key": "sales_rev", "label": "Sales Revenue Generated", "numeric": True},
            {"key": "expiry", "label": "Expiration Date", "numeric": False},
            {"key": "status", "label": "Stock Status", "numeric": False},
        ]
        status_options = ["In Stock", "Low Stock", "Expired"]
        today = date.today()

        qs = Medicines.objects.all().order_by("medicine_name")
        if q:
            qs = qs.filter(
                Q(medicine_name__icontains=q)
                | Q(category__icontains=q)
                | _id_query(q, "medicine_id")
            )

        for m in qs:
            sold_qty = MedicineSaleItems.objects.filter(medicine=m).aggregate(
                q=Coalesce(Sum("quantity"), 0)
            )["q"]
            sales_rev = MedicineSaleItems.objects.filter(medicine=m).aggregate(
                rev=Coalesce(
                    Sum(ExpressionWrapper(F("quantity") * F("unit_price"), output_field=DecimalField(max_digits=12, decimal_places=2))),
                    Decimal("0.00"),
                )
            )["rev"]
            qty = m.quantity or 0
            stock_val = Decimal(qty) * (m.price or Decimal("0.00"))

            if m.expiration_date and m.expiration_date < today:
                st = "Expired"
            elif qty <= 10:
                st = "Low Stock"
            else:
                st = "In Stock"

            if status_filter and st != status_filter:
                continue

            rows.append({
                "pk": m.medicine_id,
                "id": f"#{m.medicine_id}",
                "name": m.medicine_name,
                "category": m.category or "-",
                "unit_price": float(m.price or 0),
                "sold_qty": sold_qty,
                "stock_bal": qty,
                "stock_val": float(stock_val),
                "sales_rev": float(sales_rev),
                "expiry": str(m.expiration_date) if m.expiration_date else "-",
                "status": st,
            })

        totals = {
            "SKUs": len(rows),
            "Units Issued": sum(r["sold_qty"] for r in rows),
            "Remaining Units": sum(r["stock_bal"] for r in rows),
            "Total Asset Value": f"{sum(r['stock_val'] for r in rows):.2f}",
            "Total Sales Revenue": f"{sum(r['sales_rev'] for r in rows):.2f}",
        }

    elif mode == "accounting":
        title = "Billing & Revenue Accounting Ledger Cardex"
        columns = [
            {"key": "id", "label": "Bill #", "numeric": False},
            {"key": "date", "label": "Bill Date", "numeric": False},
            {"key": "patient", "label": "Patient Name", "numeric": False},
            {"key": "consult", "label": "Consultation Fee", "numeric": True},
            {"key": "service", "label": "Service Charge", "numeric": True},
            {"key": "total", "label": "Total Amount", "numeric": True},
            {"key": "status", "label": "Payment Status", "numeric": False},
        ]
        status_options = ["Paid", "Unpaid", "Pending"]

        qs = Bills.objects.select_related("patient").order_by("-bill_date", "-bill_id")
        if q:
            qs = qs.filter(
                Q(patient__name__icontains=q)
                | _id_query(q, "bill_id", "patient__patient_id")
            )
        if status_filter:
            if status_filter.lower() == "unpaid":
                qs = qs.filter(Q(payment_status__iexact="Unpaid") | Q(payment_status__isnull=True) | Q(payment_status=""))
            else:
                qs = qs.filter(payment_status__iexact=status_filter)
        if date_from:
            qs = qs.filter(bill_date__gte=date_from)
        if date_to:
            qs = qs.filter(bill_date__lte=date_to)

        for b in qs:
            c_fee = float(b.consultation_fee or 0)
            s_fee = float(b.service_charge or 0)
            rows.append({
                "pk": b.bill_id,
                "id": f"#{b.bill_id}",
                "date": str(b.bill_date) if b.bill_date else "-",
                "patient": b.patient.name if b.patient else "-",
                "consult": c_fee,
                "service": s_fee,
                "total": c_fee + s_fee,
                "status": (b.payment_status or "Unpaid").strip() or "Unpaid",
            })

        paid_sum = sum(r["total"] for r in rows if _is_paid_status(r["status"]))
        unpaid_sum = sum(r["total"] for r in rows if not _is_paid_status(r["status"]))
        totals = {
            "Invoices": len(rows),
            "Consultation Total": f"{sum(r['consult'] for r in rows):.2f}",
            "Service Total": f"{sum(r['service'] for r in rows):.2f}",
            "Collected (Paid)": f"{paid_sum:.2f}",
            "Receivable (Unpaid)": f"{unpaid_sum:.2f}",
            "Gross Billed": f"{(paid_sum + unpaid_sum):.2f}",
        }

    elif mode == "rx":
        title = "Clinical Prescriptions (Rx) Audit Cardex"
        columns = [
            {"key": "id", "label": "Rx #", "numeric": False},
            {"key": "date", "label": "Date", "numeric": False},
            {"key": "patient", "label": "Patient", "numeric": False},
            {"key": "doctor", "label": "Prescribing Doctor", "numeric": False},
            {"key": "diagnosis", "label": "Diagnosis", "numeric": False},
            {"key": "notes", "label": "Rx Medications & Instructions", "numeric": False},
        ]
        qs = MedicalRecords.objects.select_related("patient", "doctor").order_by("-record_date", "-record_id")
        if q:
            qs = qs.filter(
                Q(patient__name__icontains=q)
                | Q(doctor__name__icontains=q)
                | Q(diagnosis__icontains=q)
                | _id_query(q, "record_id", "patient__patient_id", "doctor__doctor_id")
            )
        if date_from:
            qs = qs.filter(record_date__gte=date_from)
        if date_to:
            qs = qs.filter(record_date__lte=date_to)

        for r in qs:
            rows.append({
                "pk": r.record_id,
                "id": f"#{r.record_id}",
                "date": str(r.record_date) if r.record_date else "-",
                "patient": r.patient.name if r.patient else "-",
                "doctor": f"Dr. {r.doctor.name}" if r.doctor else "-",
                "diagnosis": r.diagnosis or "-",
                "notes": r.treatment_notes or "-",
            })
        totals = {"Total Prescriptions": len(rows)}

    elif mode == "appointments":
        title = "Appointments & Doctor Workload Cardex"
        columns = [
            {"key": "id", "label": "Appt #", "numeric": False},
            {"key": "date", "label": "Date", "numeric": False},
            {"key": "time", "label": "Time", "numeric": False},
            {"key": "patient", "label": "Patient", "numeric": False},
            {"key": "doctor", "label": "Doctor", "numeric": False},
            {"key": "spec", "label": "Department / Specialty", "numeric": False},
            {"key": "status", "label": "Status", "numeric": False},
        ]
        status_options = ["Scheduled", "Completed", "Cancelled"]
        qs = Appointments.objects.select_related("patient", "doctor").order_by("-appointment_date", "-appointment_time")
        if q:
            qs = qs.filter(
                Q(patient__name__icontains=q)
                | Q(doctor__name__icontains=q)
                | _id_query(q, "appointment_id", "patient__patient_id", "doctor__doctor_id")
            )
        if status_filter:
            qs = qs.filter(status__iexact=status_filter)
        if date_from:
            qs = qs.filter(appointment_date__gte=date_from)
        if date_to:
            qs = qs.filter(appointment_date__lte=date_to)

        for a in qs:
            rows.append({
                "pk": a.appointment_id,
                "id": f"#{a.appointment_id}",
                "date": str(a.appointment_date),
                "time": str(a.appointment_time),
                "patient": a.patient.name if a.patient else "-",
                "doctor": f"Dr. {a.doctor.name}" if a.doctor else "-",
                "spec": a.doctor.specialization if a.doctor and a.doctor.specialization else "-",
                "status": a.status or "Scheduled",
            })
        totals = {
            "Total Visits": len(rows),
            "Completed": sum(1 for r in rows if r["status"] == "Completed"),
            "Scheduled": sum(1 for r in rows if r["status"] == "Scheduled"),
            "Cancelled": sum(1 for r in rows if r["status"] == "Cancelled"),
        }

    # Dynamic Sorting
    valid_keys = {c["key"] for c in columns}
    if sort_by in valid_keys and rows:
        reverse = sort_dir == "desc"
        rows.sort(
            key=lambda item: (item.get(sort_by) is None, item.get(sort_by)),
            reverse=reverse,
        )

    return {
        "mode": mode,
        "title": title,
        "columns": columns,
        "rows": rows,
        "totals": totals,
        "status_options": status_options,
        "q": q,
        "status_filter": status_filter,
        "date_from": date_from,
        "date_to": date_to,
        "sort_by": sort_by,
        "sort_dir": sort_dir,
    }


@login_required
def cardex_hub(request):
    ctx = _build_cardex_dataset(request)
    return render(request, "cardex_hub.html", ctx)


@login_required
def cardex_export(request):
    ctx = _build_cardex_dataset(request)
    fmt = request.GET.get("format", "xlsx")
    selected_cols_raw = request.GET.get("cols", "").strip()

    if selected_cols_raw:
        allowed = set(selected_cols_raw.split(","))
        active_cols = [c for c in ctx["columns"] if c["key"] in allowed]
        if not active_cols:
            active_cols = ctx["columns"]
    else:
        active_cols = ctx["columns"]

    filename_base = f"cardex_{ctx['mode']}_{date.today()}"

    if fmt == "xlsx":
        try:
            import openpyxl
            from openpyxl.styles import Alignment, Font, PatternFill

            wb = openpyxl.Workbook()
            ws = wb.active
            ws.title = ctx["mode"].capitalize()[:31]

            ws.append([f"Hospital HMS — {ctx['title']}"])
            ws["A1"].font = Font(size=14, bold=True, color="1A73E8")
            ws.append([f"Generated Date: {date.today()}"])
            ws.append([])

            headers = [c["label"] for c in active_cols]
            ws.append(headers)
            header_row_idx = ws.max_row
            header_fill = PatternFill(start_color="1A73E8", end_color="1A73E8", fill_type="solid")
            header_font = Font(bold=True, color="FFFFFF")

            for col_idx in range(1, len(headers) + 1):
                cell = ws.cell(row=header_row_idx, column=col_idx)
                cell.fill = header_fill
                cell.font = header_font
                cell.alignment = Alignment(horizontal="center")

            for row in ctx["rows"]:
                ws.append([row.get(c["key"], "") for c in active_cols])

            ws.append([])
            ws.append(["Accounting & Summary Totals"])
            ws.cell(row=ws.max_row, column=1).font = Font(bold=True)
            for k, v in ctx["totals"].items():
                ws.append([k, v])

            for col in ws.columns:
                max_len = 0
                col_letter = col[0].column_letter
                for cell in col:
                    val = str(cell.value or "")
                    if len(val) > max_len:
                        max_len = len(val)
                ws.column_dimensions[col_letter].width = min(max(max_len + 4, 14), 45)

            response = HttpResponse(
                content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
            )
            response["Content-Disposition"] = f'attachment; filename="{filename_base}.xlsx"'
            wb.save(response)
            return response
        except ImportError:
            pass

    response = HttpResponse(content_type="text/csv; charset=utf-8-sig")
    response["Content-Disposition"] = f'attachment; filename="{filename_base}.csv"'
    writer = csv.writer(response)
    writer.writerow([c["label"] for c in active_cols])
    for row in ctx["rows"]:
        writer.writerow([row.get(c["key"], "") for c in active_cols])
    writer.writerow([])
    for k, v in ctx["totals"].items():
        writer.writerow([k, v])
    return response


@login_required
def patient_cardex_detail(request, pk):
    patient = get_object_or_404(Patients, pk=pk)
    appointments = Appointments.objects.filter(patient=patient).select_related("doctor").order_by("-appointment_date")
    records = MedicalRecords.objects.filter(patient=patient).select_related("doctor").order_by("-record_date", "-record_id")
    bills = list(Bills.objects.filter(patient=patient).order_by("-bill_date", "-bill_id"))
    sales = MedicineSales.objects.filter(patient=patient).prefetch_related("medicinesaleitems_set__medicine").order_by("-sale_date")

    total_billed = sum((_bill_amount(b) for b in bills), Decimal("0.00"))
    unpaid_billed = sum((_bill_amount(b) for b in bills if not _is_paid_status(b.payment_status)), Decimal("0.00"))
    total_pharmacy = sales.aggregate(t=Coalesce(Sum("total_amount"), Decimal("0.00")))["t"]

    context = {
        "patient": patient,
        "appointments": appointments,
        "records": records,
        "bills": bills,
        "sales": sales,
        "total_billed": total_billed,
        "unpaid_billed": unpaid_billed,
        "total_pharmacy": total_pharmacy,
        "grand_total": total_billed + total_pharmacy,
        "today": date.today(),
    }
    return render(request, "patient_cardex_detail.html", context)


# ================= PATIENTS CRUD & CSV =================
@login_required
def patient_list(request):
    q = request.GET.get("q", "").strip()
    gender = request.GET.get("gender", "").strip()
    patients = Patients.objects.all().order_by("-patient_id")
    if q:
        patients = patients.filter(
            Q(name__icontains=q)
            | Q(phone_number__icontains=q)
            | Q(address__icontains=q)
            | _id_query(q, "patient_id")
        )
    if gender:
        patients = patients.filter(gender__iexact=gender)
    return render(
        request,
        "patient_list.html",
        {"patients": patients, "q": q, "gender": gender},
    )


@login_required
def patient_export_csv(request):
    q = request.GET.get("q", "").strip()
    gender = request.GET.get("gender", "").strip()
    patients = Patients.objects.all().order_by("-patient_id")
    if q:
        patients = patients.filter(
            Q(name__icontains=q)
            | Q(phone_number__icontains=q)
            | Q(address__icontains=q)
            | _id_query(q, "patient_id")
        )
    if gender:
        patients = patients.filter(gender__iexact=gender)

    response = HttpResponse(content_type="text/csv; charset=utf-8-sig")
    response["Content-Disposition"] = 'attachment; filename="patients_export.csv"'
    writer = csv.writer(response)
    writer.writerow(["Patient ID", "Name", "Age", "Gender", "Phone Number", "Address"])
    for p in patients:
        writer.writerow([p.patient_id, p.name, p.age, p.gender, p.phone_number, p.address])
    return response


@login_required
def patient_create(request):
    form = PatientForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect("patient_list")
    return render(
        request,
        "generic_form.html",
        {"form": form, "title": "Add New Patient", "cancel_url": "patient_list"},
    )


@login_required
def patient_update(request, pk):
    patient = get_object_or_404(Patients, pk=pk)
    form = PatientForm(request.POST or None, instance=patient)
    if form.is_valid():
        form.save()
        return redirect("patient_list")
    return render(
        request,
        "generic_form.html",
        {
            "form": form,
            "title": f"Edit Patient: {patient.name}",
            "cancel_url": "patient_list",
        },
    )


@login_required
def patient_delete(request, pk):
    patient = get_object_or_404(Patients, pk=pk)
    if request.method == "POST":
        patient.delete()
        return redirect("patient_list")
    return render(
        request,
        "generic_confirm_delete.html",
        {
            "object_name": patient.name,
            "item_type": "Patient",
            "cancel_url": "patient_list",
        },
    )


# ================= DOCTORS CRUD =================
@login_required
def doctor_list(request):
    q = request.GET.get("q", "").strip()
    doctors = Doctors.objects.all().order_by("-doctor_id")
    if q:
        doctors = doctors.filter(
            Q(name__icontains=q)
            | Q(specialization__icontains=q)
            | Q(phone_number__icontains=q)
            | _id_query(q, "doctor_id")
        )
    return render(request, "doctor_list.html", {"doctors": doctors, "q": q})


@login_required
def doctor_create(request):
    form = DoctorForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect("doctor_list")
    return render(
        request,
        "generic_form.html",
        {"form": form, "title": "Add New Doctor", "cancel_url": "doctor_list"},
    )


@login_required
def doctor_update(request, pk):
    doctor = get_object_or_404(Doctors, pk=pk)
    form = DoctorForm(request.POST or None, instance=doctor)
    if form.is_valid():
        form.save()
        return redirect("doctor_list")
    return render(
        request,
        "generic_form.html",
        {
            "form": form,
            "title": f"Edit Doctor: {doctor.name}",
            "cancel_url": "doctor_list",
        },
    )


@login_required
def doctor_delete(request, pk):
    doctor = get_object_or_404(Doctors, pk=pk)
    if request.method == "POST":
        doctor.delete()
        return redirect("doctor_list")
    return render(
        request,
        "generic_confirm_delete.html",
        {
            "object_name": doctor.name,
            "item_type": "Doctor",
            "cancel_url": "doctor_list",
        },
    )


# ================= DOCTOR SCHEDULES CRUD =================
@login_required
def schedule_list(request):
    q = request.GET.get("q", "").strip()
    working_day = request.GET.get("working_day", "").strip()
    schedules = DoctorSchedules.objects.select_related("doctor").order_by(
        "doctor__name", "start_time"
    )
    if q:
        schedules = schedules.filter(
            Q(doctor__name__icontains=q)
            | Q(doctor__specialization__icontains=q)
            | Q(working_day__icontains=q)
            | _id_query(q, "schedule_id", "doctor__doctor_id")
        )
    if working_day:
        schedules = schedules.filter(working_day__iexact=working_day)
    return render(
        request,
        "schedule_list.html",
        {"schedules": schedules, "q": q, "working_day": working_day},
    )


@login_required
def schedule_create(request):
    form = DoctorScheduleForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect("schedule_list")
    return render(
        request,
        "generic_form.html",
        {"form": form, "title": "Add Doctor Schedule", "cancel_url": "schedule_list"},
    )


@login_required
def schedule_update(request, pk):
    schedule = get_object_or_404(DoctorSchedules, pk=pk)
    form = DoctorScheduleForm(request.POST or None, instance=schedule)
    if form.is_valid():
        form.save()
        return redirect("schedule_list")
    return render(
        request,
        "generic_form.html",
        {
            "form": form,
            "title": f"Edit Schedule: {schedule.doctor}",
            "cancel_url": "schedule_list",
        },
    )


@login_required
def schedule_delete(request, pk):
    schedule = get_object_or_404(DoctorSchedules, pk=pk)
    if request.method == "POST":
        schedule.delete()
        return redirect("schedule_list")
    return render(
        request,
        "generic_confirm_delete.html",
        {
            "object_name": f"{schedule.doctor} ({schedule.working_day})",
            "item_type": "Doctor Schedule",
            "cancel_url": "schedule_list",
        },
    )


# ================= APPOINTMENTS CRUD =================
@login_required
def appointment_list(request):
    q = request.GET.get("q", "").strip()
    status = request.GET.get("status", "").strip()
    appointments = Appointments.objects.select_related("patient", "doctor").order_by(
        "-appointment_date", "-appointment_time"
    )
    if q:
        appointments = appointments.filter(
            Q(patient__name__icontains=q)
            | Q(doctor__name__icontains=q)
            | _id_query(q, "appointment_id", "patient__patient_id", "doctor__doctor_id")
        )
    if status:
        appointments = appointments.filter(status__iexact=status)
    return render(
        request,
        "appointment_list.html",
        {"appointments": appointments, "q": q, "status": status},
    )


@login_required
def appointment_create(request):
    form = AppointmentForm(
        request.POST or None, initial={"appointment_date": date.today()}
    )
    if form.is_valid():
        form.save()
        return redirect("appointment_list")
    return render(
        request,
        "generic_form.html",
        {
            "form": form,
            "title": "Schedule Appointment",
            "cancel_url": "appointment_list",
        },
    )


@login_required
def appointment_update(request, pk):
    appointment = get_object_or_404(Appointments, pk=pk)
    form = AppointmentForm(request.POST or None, instance=appointment)
    if form.is_valid():
        form.save()
        return redirect("appointment_list")
    return render(
        request,
        "generic_form.html",
        {
            "form": form,
            "title": f"Edit Appointment #{appointment.appointment_id}",
            "cancel_url": "appointment_list",
        },
    )


@login_required
def appointment_delete(request, pk):
    appointment = get_object_or_404(Appointments, pk=pk)
    if request.method == "POST":
        appointment.delete()
        return redirect("appointment_list")
    return render(
        request,
        "generic_confirm_delete.html",
        {
            "object_name": f"Appointment #{appointment.appointment_id} ({appointment.patient})",
            "item_type": "Appointment",
            "cancel_url": "appointment_list",
        },
    )


# ================= MEDICINES CRUD =================
@login_required
def medicine_list(request):
    q = request.GET.get("q", "").strip()
    stock = request.GET.get("stock", "").strip()
    today = date.today()
    expiry_threshold = today + timedelta(days=30)

    medicines = Medicines.objects.all().order_by("medicine_name")
    if q:
        medicines = medicines.filter(
            Q(medicine_name__icontains=q)
            | Q(category__icontains=q)
            | _id_query(q, "medicine_id")
        )
    if stock == "low":
        medicines = medicines.filter(quantity__lte=10)
    elif stock == "expiring":
        medicines = medicines.filter(
            expiration_date__isnull=False, expiration_date__lte=expiry_threshold
        )

    return render(
        request,
        "medicine_list.html",
        {
            "medicines": medicines,
            "q": q,
            "stock": stock,
            "today": today,
            "expiry_threshold": expiry_threshold,
        },
    )


@login_required
def medicine_create(request):
    form = MedicineForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect("medicine_list")
    return render(
        request,
        "generic_form.html",
        {"form": form, "title": "Add New Medicine", "cancel_url": "medicine_list"},
    )


@login_required
def medicine_update(request, pk):
    medicine = get_object_or_404(Medicines, pk=pk)
    form = MedicineForm(request.POST or None, instance=medicine)
    if form.is_valid():
        form.save()
        return redirect("medicine_list")
    return render(
        request,
        "generic_form.html",
        {
            "form": form,
            "title": f"Edit Medicine: {medicine.medicine_name}",
            "cancel_url": "medicine_list",
        },
    )


@login_required
def medicine_delete(request, pk):
    medicine = get_object_or_404(Medicines, pk=pk)
    if request.method == "POST":
        medicine.delete()
        return redirect("medicine_list")
    return render(
        request,
        "generic_confirm_delete.html",
        {
            "object_name": medicine.medicine_name,
            "item_type": "Medicine",
            "cancel_url": "medicine_list",
        },
    )


# ================= BILLS CRUD, INVOICES & CSV =================
@login_required
def bill_list(request):
    q = request.GET.get("q", "").strip()
    payment_status = request.GET.get("payment_status", "").strip()
    bills = Bills.objects.select_related("patient").order_by("-bill_id")
    if q:
        bills = bills.filter(
            Q(patient__name__icontains=q)
            | _id_query(q, "bill_id", "patient__patient_id")
        )
    if payment_status:
        if payment_status.lower() == "unpaid":
            bills = bills.filter(Q(payment_status__iexact="Unpaid") | Q(payment_status__isnull=True) | Q(payment_status=""))
        else:
            bills = bills.filter(payment_status__iexact=payment_status)
    return render(
        request,
        "bill_list.html",
        {"bills": bills, "q": q, "payment_status": payment_status},
    )


@login_required
def bill_export_csv(request):
    q = request.GET.get("q", "").strip()
    payment_status = request.GET.get("payment_status", "").strip()
    bills = Bills.objects.select_related("patient").order_by("-bill_id")
    if q:
        bills = bills.filter(
            Q(patient__name__icontains=q)
            | _id_query(q, "bill_id", "patient__patient_id")
        )
    if payment_status:
        if payment_status.lower() == "unpaid":
            bills = bills.filter(Q(payment_status__iexact="Unpaid") | Q(payment_status__isnull=True) | Q(payment_status=""))
        else:
            bills = bills.filter(payment_status__iexact=payment_status)

    response = HttpResponse(content_type="text/csv; charset=utf-8-sig")
    response["Content-Disposition"] = 'attachment; filename="patient_bills_export.csv"'
    writer = csv.writer(response)
    writer.writerow(
        [
            "Bill ID",
            "Patient Name",
            "Consultation Fee",
            "Service Charge",
            "Total Amount",
            "Payment Status",
            "Bill Date",
        ]
    )
    for b in bills:
        writer.writerow(
            [
                b.bill_id,
                b.patient.name if b.patient else "",
                b.consultation_fee,
                b.service_charge,
                b.total_amount,
                b.payment_status or "Unpaid",
                b.bill_date,
            ]
        )
    return response


@login_required
def bill_detail(request, pk):
    bill = get_object_or_404(Bills.objects.select_related("patient"), pk=pk)
    return render(request, "bill_detail.html", {"bill": bill})


@login_required
def bill_create(request):
    form = BillForm(request.POST or None, initial={"bill_date": date.today()})
    if form.is_valid():
        bill = form.save()
        return redirect("bill_detail", pk=bill.bill_id)
    return render(
        request,
        "generic_form.html",
        {"form": form, "title": "Create New Bill", "cancel_url": "bill_list"},
    )


@login_required
def bill_update(request, pk):
    bill = get_object_or_404(Bills, pk=pk)
    form = BillForm(request.POST or None, instance=bill)
    if form.is_valid():
        bill = form.save()
        return redirect("bill_detail", pk=bill.bill_id)
    return render(
        request,
        "generic_form.html",
        {
            "form": form,
            "title": f"Edit Bill #{bill.bill_id}",
            "cancel_url": "bill_list",
        },
    )


@login_required
def bill_delete(request, pk):
    bill = get_object_or_404(Bills, pk=pk)
    if request.method == "POST":
        bill.delete()
        return redirect("bill_list")
    return render(
        request,
        "generic_confirm_delete.html",
        {
            "object_name": f"Bill #{bill.bill_id} ({bill.patient})",
            "item_type": "Bill",
            "cancel_url": "bill_list",
        },
    )


# ================= PHARMACY POS & CSV =================
@login_required
def pos_list(request):
    q = request.GET.get("q", "").strip()
    sales = MedicineSales.objects.select_related("patient").order_by("-sale_id")
    if q:
        sales = sales.filter(
            Q(patient__name__icontains=q)
            | _id_query(q, "sale_id", "patient__patient_id")
        )
    return render(request, "pos_list.html", {"sales": sales, "q": q})


@login_required
def pos_export_csv(request):
    q = request.GET.get("q", "").strip()
    sales = MedicineSales.objects.select_related("patient").order_by("-sale_id")
    if q:
        sales = sales.filter(
            Q(patient__name__icontains=q)
            | _id_query(q, "sale_id", "patient__patient_id")
        )

    response = HttpResponse(content_type="text/csv; charset=utf-8-sig")
    response["Content-Disposition"] = 'attachment; filename="pharmacy_sales_export.csv"'
    writer = csv.writer(response)
    writer.writerow(["Receipt ID", "Patient Name", "Sale Date", "Total Amount"])
    for s in sales:
        writer.writerow(
            [
                s.sale_id,
                s.patient.name if s.patient else "Walk-in Customer",
                s.sale_date,
                s.total_amount,
            ]
        )
    return response


@login_required
def pos_create(request):
    patients = Patients.objects.all().order_by("name")
    medicines = Medicines.objects.filter(quantity__gt=0).order_by("medicine_name")

    if request.method == "POST":
        patient_id = request.POST.get("patient") or None
        med_ids = request.POST.getlist("medicine_id")
        quantities = request.POST.getlist("quantity")

        items_to_process = []
        for med_id, qty_str in zip(med_ids, quantities):
            if med_id and qty_str:
                qty = int(qty_str)
                if qty > 0:
                    items_to_process.append((int(med_id), qty))

        if not items_to_process:
            messages.error(request, "Please select at least one medicine and quantity.")
            return render(
                request, "pos_form.html", {"patients": patients, "medicines": medicines}
            )

        try:
            with transaction.atomic():
                patient_obj = (
                    Patients.objects.filter(pk=patient_id).first()
                    if patient_id
                    else None
                )
                sale = MedicineSales.objects.create(
                    patient=patient_obj, total_amount=Decimal("0.00")
                )
                grand_total = Decimal("0.00")

                for med_id, qty in items_to_process:
                    med = Medicines.objects.select_for_update().get(pk=med_id)
                    if (med.quantity or 0) < qty:
                        raise ValueError(
                            f"Insufficient stock for {med.medicine_name} (Available: {med.quantity})."
                        )

                    unit_price = med.price
                    grand_total += unit_price * qty

                    MedicineSaleItems.objects.create(
                        sale=sale,
                        medicine=med,
                        quantity=qty,
                        unit_price=unit_price,
                    )

                    med.quantity = (med.quantity or 0) - qty
                    med.save()

                sale.total_amount = grand_total
                sale.save()
                messages.success(request, f"Pharmacy Sale #{sale.sale_id} completed!")
                return redirect("pos_detail", pk=sale.sale_id)

        except ValueError as err:
            messages.error(request, str(err))

    return render(
        request, "pos_form.html", {"patients": patients, "medicines": medicines}
    )


@login_required
def pos_detail(request, pk):
    sale = get_object_or_404(MedicineSales.objects.select_related("patient"), pk=pk)
    items = MedicineSaleItems.objects.filter(sale=sale).select_related("medicine")
    for item in items:
        item.subtotal = item.quantity * item.unit_price
    return render(request, "pos_detail.html", {"sale": sale, "items": items})


# ================= RX (PRESCRIPTIONS) =================
@login_required
def rx_list(request):
    q = request.GET.get("q", "").strip()
    prescriptions = MedicalRecords.objects.select_related(
        "patient", "doctor"
    ).order_by("-record_id")
    if q:
        prescriptions = prescriptions.filter(
            Q(patient__name__icontains=q)
            | Q(doctor__name__icontains=q)
            | Q(diagnosis__icontains=q)
            | _id_query(q, "record_id", "patient__patient_id", "doctor__doctor_id")
        )
    return render(
        request, "rx_list.html", {"prescriptions": prescriptions, "q": q}
    )


@login_required
def rx_create(request):
    form = PrescriptionForm(
        request.POST or None, initial={"record_date": date.today()}
    )
    if form.is_valid():
        rx = form.save()
        return redirect("rx_detail", pk=rx.record_id)
    return render(request, "rx_form.html", {"form": form})


@login_required
def rx_detail(request, pk):
    rx = get_object_or_404(
        MedicalRecords.objects.select_related("patient", "doctor"), pk=pk
    )
    return render(request, "rx_detail.html", {"rx": rx})


@login_required
def rx_delete(request, pk):
    rx = get_object_or_404(MedicalRecords, pk=pk)
    if request.method == "POST":
        rx.delete()
        messages.success(request, f"Prescription #{pk} deleted.")
        return redirect("rx_list")
    return render(
        request,
        "generic_confirm_delete.html",
        {
            "object_name": f"Prescription #{rx.record_id} ({rx.patient})",
            "item_type": "Prescription (Rx)",
            "cancel_url": "rx_list",
        },
    )


# ================= CUSTOM USER MANAGEMENT =================
def is_admin_user(user):
    return user.is_superuser or user.is_staff


@login_required
@user_passes_test(is_admin_user)
def user_list(request):
    q = request.GET.get("q", "").strip()
    users = User.objects.all().order_by("-date_joined")
    if q:
        users = users.filter(
            Q(username__icontains=q)
            | Q(first_name__icontains=q)
            | Q(last_name__icontains=q)
            | Q(email__icontains=q)
            | _id_query(q, "id")
        )
    return render(request, "user_list.html", {"users": users, "q": q})


@login_required
@user_passes_test(is_admin_user)
def user_create(request):
    form = CustomUserCreateForm(request.POST or None)
    if form.is_valid():
        new_user = form.save()
        messages.success(request, f'User "{new_user.username}" created successfully!')
        return redirect("user_list")
    return render(
        request,
        "generic_form.html",
        {"form": form, "title": "Create System User", "cancel_url": "user_list"},
    )


@login_required
@user_passes_test(is_admin_user)
def user_delete(request, pk):
    target_user = get_object_or_404(User, pk=pk)
    if target_user == request.user:
        messages.error(request, "You cannot delete your own active account.")
        return redirect("user_list")
    if request.method == "POST":
        target_user.delete()
        messages.success(request, "User deleted.")
        return redirect("user_list")
    return render(
        request,
        "generic_confirm_delete.html",
        {
            "object_name": target_user.username,
            "item_type": "System User",
            "cancel_url": "user_list",
        },
    )
