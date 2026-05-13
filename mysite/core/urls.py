from django.contrib import admin
from django.urls import path
from core import views

urlpatterns = [
    path("", views.index, name="home"),
    path("about/", views.about, name="about"),
    path('books/', views.book_list, name='book-list'),
    path('book/<slug:book_slug>/', views.book_detail, name='book-detail'),
    path('book/<slug:book_slug>/like/', views.like_book, name='like-book'),
]
