from django.urls import path
from . import views


urlpatterns = [

    path(
        'dashboard/',
        views.dashboard,
        name='dashboard'
    ),

    # =========================
    # CUSTOMER URLs
    # =========================

    path(
        'customers/',
        views.customer_list,
        name='customer_list'
    ),

    path(
        'customers/<int:pk>/',
        views.customer_detail,
        name='customer_detail'
    ),

    path(
        'customers/create/',
        views.customer_create,
        name='customer_create'
    ),

    path(
        'customers/<int:pk>/update/',
        views.customer_update,
        name='customer_update'
    ),

    path(
        'customers/<int:pk>/delete/',
        views.customer_delete,
        name='customer_delete'
    ),


    # =========================
    # TABLE CATEGORY URLs
    # =========================

    path(
        'table-categories/',
        views.table_category_list,
        name='table_category_list'
    ),

    path(
        'table-categories/<int:pk>/',
        views.table_category_detail,
        name='table_category_detail'
    ),

    path(
        'table-categories/create/',
        views.table_category_create,
        name='table_category_create'
    ),

    path(
        'table-categories/<int:pk>/update/',
        views.table_category_update,
        name='table_category_update'
    ),

    path(
        'table-categories/<int:pk>/delete/',
        views.table_category_delete,
        name='table_category_delete'
    ),


    # =========================
    # TABLE URLs
    # =========================

    path(
        'tables/',
        views.table_list,
        name='table_list'
    ),

    path(
        'tables/<int:pk>/',
        views.table_detail,
        name='table_detail'
    ),

    path(
        'tables/create/',
        views.table_create,
        name='table_create'
    ),

    path(
        'tables/<int:pk>/update/',
        views.table_update,
        name='table_update'
    ),

    path(
        'tables/<int:pk>/delete/',
        views.table_delete,
        name='table_delete'
    ),


    # =========================
    # RESERVATION STATUS URLs
    # =========================

    path(
        'reservation-statuses/',
        views.reservation_status_list,
        name='reservation_status_list'
    ),

    path(
        'reservation-statuses/<int:pk>/',
        views.reservation_status_detail,
        name='reservation_status_detail'
    ),

    path(
        'reservation-statuses/create/',
        views.reservation_status_create,
        name='reservation_status_create'
    ),

    path(
        'reservation-statuses/<int:pk>/update/',
        views.reservation_status_update,
        name='reservation_status_update'
    ),

    path(
        'reservation-statuses/<int:pk>/delete/',
        views.reservation_status_delete,
        name='reservation_status_delete'
    ),

    # =========================
    # RESERVATION URLs
    # =========================

    path(
        'reservations/',
        views.reservation_list,
        name='reservation_list'
    ),

    path(
        'reservations/<int:pk>/',
        views.reservation_detail,
        name='reservation_detail'
    ),

    path(
        'reservations/create/',
        views.reservation_create,
        name='reservation_create'
    ),

    path(
        'reservations/<int:pk>/update/',
        views.reservation_update,
        name='reservation_update'
    ),

    path(
        'reservations/<int:pk>/delete/',
        views.reservation_delete,
        name='reservation_delete'
    ),

    # =========================
    # PAYMENT URLs
    # =========================

    path(
        'payments/',
        views.payment_list,
        name='payment_list'
    ),

    path(
        'payments/<int:pk>/',
        views.payment_detail,
        name='payment_detail'
    ),

    path(
        'payments/create/',
        views.payment_create,
        name='payment_create'
    ),

    path(
        'payments/<int:pk>/update/',
        views.payment_update,
        name='payment_update'
    ),

    path(
        'payments/<int:pk>/delete/',
        views.payment_delete,
        name='payment_delete'
    ),

    # =========================
    # AUDIT LOG URLs
    # =========================

    path(
        'audit-logs/',
        views.audit_log_list,
        name='audit_log_list'
    ),

    path(
        'audit-logs/<int:pk>/',
        views.audit_log_detail,
        name='audit_log_detail'
    ),

]