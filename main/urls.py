
from django.contrib import admin
from django.conf import settings
from django.conf.urls.static import static
from django.urls import path, include

from cloth.views import buyer_list
from myShop.views import product_detail, product_list
from users.views import register_view, auth_login, auth_logout, profile_view

urlpatterns = [
    path('admin/', admin.site.urls),

    path('', include('book.links')),

    path('register/', register_view),
    path('login/', auth_login),
    path('logout/', auth_logout),
    path('profile/', profile_view),
    path('captcha/', include('captcha.urls')),
    
    path('product_list/', product_list),
    path('product_list/<int:id>/', product_detail),


    path('buyer_list/', buyer_list),

    # path('about_me/', about_me),
    # path('writers/', writers),
    # path('dateTime/', dateTime),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
