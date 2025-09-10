from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import BookLoan, Reservation

def loan_list(request):
    loans = BookLoan.objects.select_related("copy", "borrower").all().order_by("-checkout_date")
    return render(request, "management/loan_list.html", {"loans": loans})

def reservation_list(request):
    reservations = Reservation.objects.select_related("book", "user", "branch").all().order_by("-request_date")
    return render(request, "management/reservation_list.html", {"reservations": reservations})

@login_required
def my_loans(request):
    """Lista de préstamos del usuario logueado"""
    loans = BookLoan.objects.filter(borrower=request.user)
    return render(request, "management/my_loans.html", {"loans": loans})

@login_required
def my_reservations(request):
    """Lista de reservaciones del usuario logueado"""
    reservations = Reservation.objects.filter(user=request.user)
    return render(request, "management/my_reservations.html", {"reservations": reservations})