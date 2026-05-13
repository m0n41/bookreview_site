from django.shortcuts import render, redirect, get_object_or_404
from django.http import (
    HttpResponse,
    HttpRequest,
    HttpResponseNotFound,
    HttpResponsePermanentRedirect,
    Http404,
    HttpResponseBadRequest,
)
from django.urls import reverse
from datetime import datetime
from django.core.paginator import Paginator
from django.db.models import F, Q
from django.db.models import Avg
from core.models import Author, Genre, Book, Review


def custom_404(request, exception=None):
    return HttpResponseNotFound("<h1>404 - Страница не найдена</h1>")


def custom_400(request, exception=None):
    return HttpResponseBadRequest("<h1>400 - Неверный запрос</h1>")


def index(request):
    return HttpResponse("Главная страница блога")


def about(request):
    return HttpResponsePermanentRedirect(reverse("home"))

def book_list(request):
    
    q_get = request.GET.get("q")
    genre_get = request.GET.get("genre")
    
    books = Book.available.all()
    
    if genre_get:
        books = books.filter(genres__slug=genre_get)
    
    if q_get:
        books = books.filter(Q(title__icontains=q_get) | Q(author__name__icontains=q_get))
    
    context = {
        "books": books,
        "search_query": q_get,
        "selected_genre": genre_get,
    }
    return render(request, "core/book_list.html", context)

def book_detail(request, book_slug):
    book = get_object_or_404(Book, slug=book_slug)
    if request.method == "GET":
        rating = book.reviews.aggregate(Avg("rating"))["rating__avg"]
        ots = book.reviews.filter(is_approved=True)
        
        context = {
            "book":book,
            "rating": rating,
            "ots": ots,
        }
        
        return render(request, "core/book_detail.html", context)
    
    elif request.method == "POST":
        review_text = request.POST.get("review_text")
        review_rating = request.POST.get("review_rating")
        username = request.POST.get("username")
        
        if not username or not username.strip():
            return HttpResponseBadRequest("Имя пользователя не может быть пустым.")
        
        if not review_rating or not review_rating.isdigit() or int(review_rating) < 1 or int(review_rating) > 5:
            return HttpResponseBadRequest("Рейтинг должен быть числом от 1 до 5.")
        
        Review.objects.create(book=book, username=username.strip(), text=review_text, rating=int(review_rating), is_approved=True)
        
        return redirect("book-detail", book_slug=book_slug)
        
def like_book(request, book_slug):
    slug_book = get_object_or_404(Book, slug=book_slug)
    
    slug_book.likes_count = F("likes_count") + 1
    slug_book.save(update_fields=["likes_count"])
    return redirect("book-list")
