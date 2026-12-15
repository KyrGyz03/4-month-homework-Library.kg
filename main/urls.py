
from django.contrib import admin
from django.conf import settings
from django.conf.urls.static import static
from django.urls import path, include

from myShop.views import product_detail, product_list

urlpatterns = [
    path('admin/', admin.site.urls),

    path('', include('book.links')),
    
    path('product_list/', product_list),
    path('product_list/<int:id>/', product_detail),

    path('', include('cloth.links')),
    path('', include('users.links')),

    path('', include('CineBoard.links'))
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
