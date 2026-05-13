from django.db import models
from django.utils.text import slugify
from unidecode import unidecode
from django.core.validators import MinValueValidator, MaxValueValidator


class Author(models.Model):
    name = models.CharField(max_length=100)
    bio = models.TextField(max_length=255, blank=True)
    slug = models.SlugField(max_length=100, unique=True, blank=True)
    
    def __str__(self):
        return self.name
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug= slugify(unidecode(self.name))
        super().save(*args, **kwargs)
    
class Genre(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(max_length=100, unique=True, blank=True)
    
    def __str__(self):
        return self.name
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(unidecode(self.name))
        super().save(*args, **kwargs)

class AvailableManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(is_available=True)

class Book(models.Model):
    title = models.CharField(max_length=100)
    slug = models.SlugField(max_length=100, unique=True, blank=True)
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
    genres = models.ManyToManyField(Genre)
    description = models.TextField(max_length=255, blank=True)
    publish_year = models.IntegerField(null=True, blank=True)
    is_available = models.BooleanField(default=True)
    likes_count = models.IntegerField(default=0)
    objects = models.Manager()
    available = AvailableManager()
    
    class Meta:
        ordering = ["title"]
        
        indexes = [
            models.Index(fields=["slug"]),
            models.Index(fields=["author"]),
            models.Index(fields=["-likes_count"]),
        ]

class Review(models.Model):
    IntegerChoices = (
        (1, "1"),
        (2, "2"),
        (3, "3"),
        (4, "4"),
        (5, "5"),
    )
    
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name="reviews")
    username = models.CharField(max_length=100)
    text = models.TextField(max_length=255, blank=True)
    rating = models.IntegerField(choices=IntegerChoices, validators=[MinValueValidator(1), MaxValueValidator(5)])
    created_at = models.DateTimeField(auto_now_add=True)
    is_approved = models.BooleanField(default=False)