from django import forms
from .models import (
    Customer,
    TableCategory,
    Table,
    ReservationStatus,
    Reservation,
    Payment,
)


class CustomerForm(forms.ModelForm):
    class Meta:
        model = Customer
        fields = [
            'first_name',
            'last_name',
            'email',
            'phone',
        ]


class TableCategoryForm(forms.ModelForm):
    class Meta:
        model = TableCategory
        fields = [
            'name',
            'description',
        ]


class TableForm(forms.ModelForm):
    class Meta:
        model = Table
        fields = [
            'table_number',
            'table_category',
            'seat_capacity',
            'location',
            'is_active',
        ]

        widgets = {
            'seat_capacity': forms.NumberInput(
                attrs={'min': 1}
            ),
        }


class ReservationStatusForm(forms.ModelForm):
    class Meta:
        model = ReservationStatus
        fields = [
            'name',
            'description',
            'is_active',
        ]


class ReservationForm(forms.ModelForm):
    class Meta:
        model = Reservation
        fields = [
            'customer',
            'table',
            'reservation_date',
            'start_time',
            'end_time',
            'guests',
            'status',
            'notes',
        ]

        widgets = {
            'reservation_date': forms.DateInput(
                attrs={'type': 'date'}
            ),
            'start_time': forms.TimeInput(
                attrs={'type': 'time'}
            ),
            'end_time': forms.TimeInput(
                attrs={'type': 'time'}
            ),
            'guests': forms.NumberInput(
                attrs={'min': 1}
            ),
        }

    def clean_guests(self):
        guests = self.cleaned_data.get('guests')

        if guests is not None and guests <= 0:
            raise forms.ValidationError(
                'Number of guests must be greater than zero.'
            )

        return guests

    def clean(self):
        cleaned_data = super().clean()

        start_time = cleaned_data.get('start_time')
        end_time = cleaned_data.get('end_time')
        guests = cleaned_data.get('guests')
        table = cleaned_data.get('table')

        if start_time and end_time:
            if end_time <= start_time:
                raise forms.ValidationError(
                    'End time must be later than start time.'
                )

        if guests and table:
            if guests > table.seat_capacity:
                raise forms.ValidationError(
                    f'This table can only accommodate '
                    f'{table.seat_capacity} guests.'
                )

        return cleaned_data


class PaymentForm(forms.ModelForm):
    class Meta:
        model = Payment
        fields = [
            'reservation',
            'amount',
            'payment_method',
            'status',
            'paid_at',
            'transaction_ref',
        ]

        widgets = {
            'amount': forms.NumberInput(
                attrs={
                    'step': '0.01',
                    'min': '0'
                }
            ),
            'paid_at': forms.DateTimeInput(
                attrs={'type': 'datetime-local'}
            ),
        }

class TableForm(forms.ModelForm):

    class Meta:
        model = Table

        fields = [
            'table_number',
            'table_category',
            'seat_capacity',
            'location',
            'is_active',
        ]

        labels = {
            'table_number': 'Table Number',
            'table_category': 'Table Category',
            'seat_capacity': 'Seat Capacity',
            'location': 'Location',
            'is_active': 'Active',
        }

        widgets = {
            'table_number': forms.TextInput(attrs={
                'placeholder': 'Example: T01'
            }),

            'seat_capacity': forms.NumberInput(attrs={
                'min': 1
            }),

            'location': forms.TextInput(attrs={
                'placeholder': 'Example: Main Dining Area'
            }),
        }

class ReservationStatusForm(forms.ModelForm):

    class Meta:
        model = ReservationStatus

        fields = [
            'name',
            'description',
            'is_active',
        ]

        labels = {
            'name': 'Status Name',
            'description': 'Description',
            'is_active': 'Active',
        }

        widgets = {
            'name': forms.TextInput(attrs={
                'placeholder': 'Example: Confirmed'
            }),

            'description': forms.Textarea(attrs={
                'placeholder': 'Describe this reservation status',
                'rows': 4
            }),
        }

class ReservationForm(forms.ModelForm):

    class Meta:
        model = Reservation

        fields = [
            'customer',
            'table',
            'reservation_date',
            'start_time',
            'end_time',
            'guests',
            'status',
            'notes',
        ]

        labels = {
            'customer': 'Customer',
            'table': 'Table',
            'reservation_date': 'Reservation Date',
            'start_time': 'Start Time',
            'end_time': 'End Time',
            'guests': 'Number of Guests',
            'status': 'Reservation Status',
            'notes': 'Notes',
        }

        widgets = {
            'reservation_date': forms.DateInput(
                attrs={
                    'type': 'date'
                }
            ),

            'start_time': forms.TimeInput(
                attrs={
                    'type': 'time'
                }
            ),

            'end_time': forms.TimeInput(
                attrs={
                    'type': 'time'
                }
            ),

            'guests': forms.NumberInput(
                attrs={
                    'min': 1
                }
            ),

            'notes': forms.Textarea(
                attrs={
                    'rows': 4,
                    'placeholder': 'Optional reservation notes'
                }
            ),
        }

class PaymentForm(forms.ModelForm):

    class Meta:
        model = Payment

        fields = [
            'reservation',
            'amount',
            'payment_method',
            'status',
            'paid_at',
            'transaction_ref',
        ]

        labels = {
            'reservation': 'Reservation',
            'amount': 'Amount',
            'payment_method': 'Payment Method',
            'status': 'Payment Status',
            'paid_at': 'Paid At',
            'transaction_ref': 'Transaction Reference',
        }

        widgets = {
            'amount': forms.NumberInput(
                attrs={
                    'step': '0.01',
                    'min': '0'
                }
            ),

            'payment_method': forms.TextInput(
                attrs={
                    'placeholder': 'e.g. Cash, GCash, Bank Transfer'
                }
            ),

            'paid_at': forms.DateTimeInput(
                attrs={
                    'type': 'datetime-local'
                }
            ),

            'transaction_ref': forms.TextInput(
                attrs={
                    'placeholder': 'Optional transaction reference'
                }
            ),
        }