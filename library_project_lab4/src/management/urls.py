from django.urls import path
from . import views

urlpatterns = [
    path("loans/", views.loan_list, name="loan_list"),
    path("reservations/", views.reservation_list, name="reservation_list"),

    path("my/loans/", views.my_loans, name="my_loans"),
    path("my/reservations/", views.my_reservations, name="my_reservations"),
]

