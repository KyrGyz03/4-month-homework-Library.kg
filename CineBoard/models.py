from django.conf import settings
from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

# Create your models here.
class Genre(models.Model):
    genre = models.CharField(verbose_name='Жанр: ', max_length=50)

    def __str__(self):
        return self.genre
    
class Movie(models.Model):
    name = models.CharField(verbose_name='Название фильма: ', max_length= 100)
    description = models.TextField(verbose_name='Описание: ')
    genre = models.ManyToManyField(Genre, related_name='movies')
    release = models.PositiveBigIntegerField(verbose_name='Год релиза: ')
    created_at = models.DateField(auto_now_add=True)
    director = models.CharField(verbose_name='Режжисер: ', max_length=100)

    def __str__(self):
        return f'{self.name} -- {self.release}'
class Comments(models.Model):
    movie_choice = models.ForeignKey(Movie, on_delete=models.CASCADE, null=True, related_name='comments')
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name='movie_comments')
    text = models.TextField()
    mark = models.FloatField(default= 10.0,  validators=[MinValueValidator(1.0), MaxValueValidator(10.0)])
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.movie_choice} -- {self.mark}'
