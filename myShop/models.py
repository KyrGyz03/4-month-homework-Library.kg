from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

class Category(models.Model):
    title = models.CharField(verbose_name='Название категории', max_length=100)

    def __str__(self):
        return self.title

# Create your models here.
class Product(models.Model):
    name = models.CharField(max_length=100, verbose_name='Наименование товара: ')
    description = models.TextField(verbose_name='Описание товара: ')
    price = models.FloatField(verbose_name='Цена за единцу: ')
    stock = models.IntegerField(verbose_name='Остаток: ')
    image = models.ImageField(verbose_name='Изображение товара: ', upload_to='shop/list', blank=True, null=True)
    video_url = models.URLField(null=True, blank=True, verbose_name='Ссылка на видео-обзор: ')
    color = models.CharField(verbose_name='Цвето товара: ', max_length=100)
    product_type = models.ManyToManyField(Category, null=True)

    def __str__(self):
        return f'{self.name} -- {self.product_type}'

class serialNumber(models.Model):
    product_choice = models.OneToOneField(Product, on_delete=models.CASCADE)
    product_number = models.IntegerField(max_length=20, verbose_name='Серийный номер товара: ')

    def __str__(self):
        return f'{self.product_choice} | {self.product_number}'

class Commentary(models.Model):
    product_choice = models.ForeignKey(Product, on_delete=models.CASCADE, null=True, related_name='reviews')
    comment_text = models.TextField(blank=True, verbose_name='Ваш комментарий: ')
    mark = models.FloatField(default=5.0, validators=[MinValueValidator(1.0), MaxValueValidator(5.0)])
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.product_choice} | {self.mark}'

    