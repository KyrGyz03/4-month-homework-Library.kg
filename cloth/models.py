from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

# Create your models here.

class Cloth(models.Model):
    # brand = models.CharField(max_length=100, verbose_name='Брэнд одежды')
    # type = models.CharField(max_length=100, verbose_name='Тип одежды: ')

    name = models.CharField(max_length=100, verbose_name='Название одежды (тип + брэнд): ')

    def __str__(self):
        return self.name

    
class Buyer(models.Model):
    name = models.CharField(max_length=100, verbose_name='Имя покупателя: ')

    PAYMENT_METHOD = (
        ('Оплата картой', 'Оплата картой'),
        ('Оплата онлайн', 'Оплата онлайн'),
        ('Наличная оплата', 'Наличная оплата'),
    )
    method = models.CharField(max_length=50, choices=PAYMENT_METHOD, default='Оплата картой', verbose_name='Выберите способ оплаты: ')
    bank_card = models.IntegerField(max_length=15, verbose_name='Номер карты: ', blank=True, null= True, 
                                    help_text='Если наличная оплата - можете не вводить номер карты')

    purchase = models.ManyToManyField(Cloth, blank=True, null=True)
    purchase_data = models.DateTimeField(auto_now_add=True, null=True)

    def __str__(self):
        return f'{self.name} -- {self.purchase_data}'


class ProductNumber(models.Model):
    cloth_choice = models.OneToOneField(Cloth, on_delete=models.CASCADE)
    cloth_number = models.PositiveIntegerField(max_length=40, verbose_name='Товарный код одежды: ')

    def __str__(self):
        return f'{self.cloth_choice} -- {self.cloth_number}'

class CommentCloth(models.Model):
    cloth_choice = models.ForeignKey(Cloth, on_delete=models.CASCADE, null=True, related_name='reviews')
    comment =   models.TextField(blank=True)
    mark = models.FloatField(default=5.0, validators=[MinValueValidator(1.0), MaxValueValidator(5.0)])
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.cloth_choice} | {self.mark}'
    
