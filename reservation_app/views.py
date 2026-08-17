from django.shortcuts import render, get_object_or_404, redirect

from .models import Customer
from .forms import CustomerForm


# =========================
# CUSTOMER VIEWS
# =========================

def customer_list(request):
    customers = Customer.objects.all().order_by('last_name', 'first_name')

    return render(
        request,
        'reservation_app/customer_list.html',
        {'customers': customers}
    )


def customer_detail(request, pk):
    customer = get_object_or_404(Customer, pk=pk)

    return render(
        request,
        'reservation_app/customer_detail.html',
        {'customer': customer}
    )


def customer_create(request):
    if request.method == 'POST':
        form = CustomerForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('customer_list')

    else:
        form = CustomerForm()

    return render(
        request,
        'reservation_app/customer_form.html',
        {'form': form}
    )


def customer_update(request, pk):
    customer = get_object_or_404(Customer, pk=pk)

    if request.method == 'POST':
        form = CustomerForm(request.POST, instance=customer)

        if form.is_valid():
            form.save()
            return redirect('customer_detail', pk=customer.pk)

    else:
        form = CustomerForm(instance=customer)

    return render(
        request,
        'reservation_app/customer_form.html',
        {
            'form': form,
            'customer': customer
        }
    )


def customer_delete(request, pk):
    customer = get_object_or_404(Customer, pk=pk)

    if request.method == 'POST':
        customer.delete()
        return redirect('customer_list')

    return render(
        request,
        'reservation_app/customer_confirm_delete.html',
        {'customer': customer}
    )

# =========================
# TABLE CATEGORY VIEWS
# =========================

from .models import TableCategory
from .forms import TableCategoryForm


def table_category_list(request):
    categories = TableCategory.objects.all().order_by('name')

    return render(
        request,
        'reservation_app/table_category_list.html',
        {'categories': categories}
    )


def table_category_detail(request, pk):
    category = get_object_or_404(TableCategory, pk=pk)

    return render(
        request,
        'reservation_app/table_category_detail.html',
        {'category': category}
    )


def table_category_create(request):
    if request.method == 'POST':
        form = TableCategoryForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('table_category_list')

    else:
        form = TableCategoryForm()

    return render(
        request,
        'reservation_app/table_category_form.html',
        {'form': form}
    )


def table_category_update(request, pk):
    category = get_object_or_404(TableCategory, pk=pk)

    if request.method == 'POST':
        form = TableCategoryForm(
            request.POST,
            instance=category
        )

        if form.is_valid():
            form.save()
            return redirect(
                'table_category_detail',
                pk=category.pk
            )

    else:
        form = TableCategoryForm(instance=category)

    return render(
        request,
        'reservation_app/table_category_form.html',
        {
            'form': form,
            'category': category
        }
    )


def table_category_delete(request, pk):
    category = get_object_or_404(TableCategory, pk=pk)

    if request.method == 'POST':
        category.delete()
        return redirect('table_category_list')

    return render(
        request,
        'reservation_app/table_category_confirm_delete.html',
        {'category': category}
    )

# =========================
# TABLE VIEWS
# =========================

from .models import Table
from .forms import TableForm


def table_list(request):
    tables = Table.objects.select_related(
        'table_category'
    ).all().order_by('table_number')

    return render(
        request,
        'reservation_app/table_list.html',
        {'tables': tables}
    )


def table_detail(request, pk):
    table = get_object_or_404(
        Table.objects.select_related('table_category'),
        pk=pk
    )

    return render(
        request,
        'reservation_app/table_detail.html',
        {'table': table}
    )


def table_create(request):
    if request.method == 'POST':
        form = TableForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('table_list')

    else:
        form = TableForm()

    return render(
        request,
        'reservation_app/table_form.html',
        {'form': form}
    )


def table_update(request, pk):
    table = get_object_or_404(Table, pk=pk)

    if request.method == 'POST':
        form = TableForm(
            request.POST,
            instance=table
        )

        if form.is_valid():
            form.save()

            return redirect(
                'table_detail',
                pk=table.pk
            )

    else:
        form = TableForm(instance=table)

    return render(
        request,
        'reservation_app/table_form.html',
        {
            'form': form,
            'table': table
        }
    )


def table_delete(request, pk):
    table = get_object_or_404(Table, pk=pk)

    if request.method == 'POST':
        table.delete()
        return redirect('table_list')

    return render(
        request,
        'reservation_app/table_confirm_delete.html',
        {'table': table}
    )

# =========================
# RESERVATION STATUS VIEWS
# =========================

from .models import ReservationStatus
from .forms import ReservationStatusForm


def reservation_status_list(request):
    statuses = ReservationStatus.objects.all().order_by('name')

    return render(
        request,
        'reservation_app/reservation_status_list.html',
        {'statuses': statuses}
    )


def reservation_status_detail(request, pk):
    status = get_object_or_404(
        ReservationStatus,
        pk=pk
    )

    return render(
        request,
        'reservation_app/reservation_status_detail.html',
        {'status': status}
    )


def reservation_status_create(request):
    if request.method == 'POST':
        form = ReservationStatusForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('reservation_status_list')

    else:
        form = ReservationStatusForm()

    return render(
        request,
        'reservation_app/reservation_status_form.html',
        {'form': form}
    )


def reservation_status_update(request, pk):
    status = get_object_or_404(
        ReservationStatus,
        pk=pk
    )

    if request.method == 'POST':
        form = ReservationStatusForm(
            request.POST,
            instance=status
        )

        if form.is_valid():
            form.save()

            return redirect(
                'reservation_status_detail',
                pk=status.pk
            )

    else:
        form = ReservationStatusForm(
            instance=status
        )

    return render(
        request,
        'reservation_app/reservation_status_form.html',
        {
            'form': form,
            'status': status
        }
    )


def reservation_status_delete(request, pk):
    status = get_object_or_404(
        ReservationStatus,
        pk=pk
    )

    if request.method == 'POST':
        status.delete()
        return redirect('reservation_status_list')

    return render(
        request,
        'reservation_app/reservation_status_confirm_delete.html',
        {'status': status}
    )

# =========================
# RESERVATION VIEWS
# =========================

from .models import Reservation
from .forms import ReservationForm


def reservation_list(request):
    reservations = Reservation.objects.select_related(
        'customer',
        'table',
        'status'
    ).all()

    return render(
        request,
        'reservation_app/reservation_list.html',
        {'reservations': reservations}
    )


def reservation_detail(request, pk):
    reservation = get_object_or_404(
        Reservation.objects.select_related(
            'customer',
            'table',
            'status'
        ),
        pk=pk
    )

    return render(
        request,
        'reservation_app/reservation_detail.html',
        {'reservation': reservation}
    )


def reservation_create(request):
    if request.method == 'POST':
        form = ReservationForm(request.POST)

        if form.is_valid():
            reservation = form.save()

            AuditLog.objects.create(
                reservation=reservation,
                action='Created Reservation',
                performed_by=request.user if request.user.is_authenticated else None,
                details=f'Reservation #{reservation.id} was created.'
            )

            return redirect(
                'reservation_detail',
                pk=reservation.pk
            )

    else:
        form = ReservationForm()

    return render(
        request,
        'reservation_app/reservation_form.html',
        {'form': form}
    )


def reservation_update(request, pk):
    reservation = get_object_or_404(
        Reservation,
        pk=pk
    )

    if request.method == 'POST':
        form = ReservationForm(
            request.POST,
            instance=reservation
        )

        if form.is_valid():
            reservation = form.save()

            AuditLog.objects.create(
                reservation=reservation,
                action='Updated Reservation',
                performed_by=request.user if request.user.is_authenticated else None,
                details=f'Reservation #{reservation.id} was updated.'
            )

            return redirect(
                'reservation_detail',
                pk=reservation.pk
            )

    else:
        form = ReservationForm(
            instance=reservation
        )

    return render(
        request,
        'reservation_app/reservation_form.html',
        {
            'form': form,
            'reservation': reservation
        }
    )


def reservation_delete(request, pk):
    reservation = get_object_or_404(
        Reservation,
        pk=pk
    )

    if request.method == 'POST':
        reservation.delete()
        return redirect('reservation_list')

    return render(
        request,
        'reservation_app/reservation_confirm_delete.html',
        {'reservation': reservation}
    )

# =========================
# PAYMENT VIEWS
# =========================

from .models import Payment
from .forms import PaymentForm


def payment_list(request):
    payments = Payment.objects.select_related(
        'reservation',
        'reservation__customer',
        'reservation__table'
    ).all()

    return render(
        request,
        'reservation_app/payment_list.html',
        {'payments': payments}
    )


def payment_detail(request, pk):
    payment = get_object_or_404(
        Payment.objects.select_related(
            'reservation',
            'reservation__customer',
            'reservation__table'
        ),
        pk=pk
    )

    return render(
        request,
        'reservation_app/payment_detail.html',
        {'payment': payment}
    )


def payment_create(request):
    if request.method == 'POST':
        form = PaymentForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('payment_list')

    else:
        form = PaymentForm()

    return render(
        request,
        'reservation_app/payment_form.html',
        {'form': form}
    )


def payment_update(request, pk):
    payment = get_object_or_404(
        Payment,
        pk=pk
    )

    if request.method == 'POST':
        form = PaymentForm(
            request.POST,
            instance=payment
        )

        if form.is_valid():
            form.save()

            return redirect(
                'payment_detail',
                pk=payment.pk
            )

    else:
        form = PaymentForm(
            instance=payment
        )

    return render(
        request,
        'reservation_app/payment_form.html',
        {
            'form': form,
            'payment': payment
        }
    )


def payment_delete(request, pk):
    payment = get_object_or_404(
        Payment,
        pk=pk
    )

    if request.method == 'POST':
        payment.delete()
        return redirect('payment_list')

    return render(
        request,
        'reservation_app/payment_confirm_delete.html',
        {'payment': payment}
    )

# =========================
# AUDIT LOG VIEWS
# =========================

from .models import AuditLog


def audit_log_list(request):
    audit_logs = AuditLog.objects.select_related(
        'reservation',
        'reservation__customer',
        'reservation__table',
        'performed_by'
    ).all()

    return render(
        request,
        'reservation_app/audit_log_list.html',
        {'audit_logs': audit_logs}
    )


def audit_log_detail(request, pk):
    audit_log = get_object_or_404(
        AuditLog.objects.select_related(
            'reservation',
            'reservation__customer',
            'reservation__table',
            'performed_by'
        ),
        pk=pk
    )

    return render(
        request,
        'reservation_app/audit_log_detail.html',
        {'audit_log': audit_log}
    )

# =========================
# DASHBOARD
# =========================

from django.db.models import Sum, Count


def dashboard(request):
    total_customers = Customer.objects.count()
    total_tables = Table.objects.count()
    active_tables = Table.objects.filter(is_active=True).count()
    total_reservations = Reservation.objects.count()
    total_payments = Payment.objects.count()

    pending_payments = Payment.objects.filter(
        status='PENDING'
    ).count()

    paid_payments = Payment.objects.filter(
        status='PAID'
    ).count()

    total_paid_amount = Payment.objects.filter(
        status='PAID'
    ).aggregate(
        total=Sum('amount')
    )['total'] or 0

    return render(
        request,
        'reservation_app/dashboard.html',
        {
            'total_customers': total_customers,
            'total_tables': total_tables,
            'active_tables': active_tables,
            'total_reservations': total_reservations,
            'total_payments': total_payments,
            'pending_payments': pending_payments,
            'paid_payments': paid_payments,
            'total_paid_amount': total_paid_amount,
        }
    )