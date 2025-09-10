from django.shortcuts import render
from django.db.models import Count
from library.models import Book, Author, Category, Publisher

def dashboard(request):
    context = {
        "total_books": Book.objects.count(),
        "total_authors": Author.objects.count(),
        "total_categories": Category.objects.count(),
        "total_publishers": Publisher.objects.count(),
        "top_categories": Category.objects.annotate(
            book_count=Count("books")
        ).order_by("-book_count")[:5],
    }
    return render(request, "analytics/dashboard.html", context)
