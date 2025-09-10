from django.contrib import admin
from .models import LibraryBranch, BookCopy, BookLoan, Reservation

@admin.register(LibraryBranch)
class LibraryBranchAdmin(admin.ModelAdmin):
    list_display = ("name", "address", "phone", "email", "opening_hours")
    search_fields = ("name", "address")

@admin.register(BookCopy)
class BookCopyAdmin(admin.ModelAdmin):
    list_display = ("book", "branch", "condition", "inventory_number", "is_available")
    list_filter = ("branch", "condition", "is_available")
    search_fields = ("inventory_number", "book__title")

@admin.register(BookLoan)
class BookLoanAdmin(admin.ModelAdmin):
    list_display = ("copy", "borrower", "checkout_date", "due_date", "return_date", "status")
    list_filter = ("status", "checkout_date", "due_date")
    search_fields = ("copy__book__title", "borrower__username")

@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    list_display = ("book", "user", "branch", "request_date", "status")
    list_filter = ("status", "branch")
    search_fields = ("book__title", "user__username")
