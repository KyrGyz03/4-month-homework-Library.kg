from django.contrib import admin
from .models import Cloth, CommentCloth, Buyer, ProductNumber
# Register your models here.

admin.site.register(Cloth)
admin.site.register(CommentCloth)
admin.site.register(Buyer)
admin.site.register(ProductNumber)
