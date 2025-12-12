from django.shortcuts import render
from apps.settings.models import Settings

def get_settings():
    return Settings.objects.last()  # безопасный универсальный метод

def index(request):
    settings = get_settings()
    return render(request, 'index.html', {"settings": settings})

def contact(request):
    settings = get_settings()
    return render(request, 'contact-us.html', {"settings": settings})

def about(request):
    settings = get_settings()
    return render(request, 'about.html', {"settings": settings})

def gallery_masonry(request):
    settings = get_settings()
    return render(request, 'gallery-masonry.html', {"settings": settings})

def book_table(request):
    settings = get_settings()
    return render(request, 'book-table.html', {"settings": settings})

def blog_list(request):
    settings = get_settings()
    return render(request, 'blog-list.html', {"settings": settings})
