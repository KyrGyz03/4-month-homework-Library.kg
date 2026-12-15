from django.contrib import admin
from .models import Movie, Genre, Comments
# Register your models here.
admin.site.register(Movie)
admin.site.register(Genre)
admin.site.register(Comments)