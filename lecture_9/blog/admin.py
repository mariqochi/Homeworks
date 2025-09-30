from django.contrib import admin
from .models import BlogPost, BlogPostImage, Author, BlogPostCover

admin.site.register(BlogPost)
admin.site.register(BlogPostImage)
admin.site.register(Author)
admin.site.register(BlogPostCover)