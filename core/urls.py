"""
URL configuration for core project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from django.conf.urls.static import static
from django.conf import settings

from apps.settings.views import index, contact, about, gallery_masonry, book_table, blog_list

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', index, name="index-page"),
    path('contacts/', contact, name="contact-page"),
    path('about.html/', about, name="about-page"),
    path('gallery-masonry/', gallery_masonry, name="gallery-page"),
    path('book-table/', book_table, name="book-table-page"),
    path('blog/', blog_list, name="blog-list-page"),
]
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)