
from django.contrib import admin
from django.conf import settings
from django.conf.urls.static import static
from django.urls import path, include
from book.views import about_me, writers, dateTime, book_list, book_detail, \
    update_book, delete_book, create_book
from cloth.views import buyer_list
from myShop.views import product_detail, product_list
from users.views import register_view, auth_login, auth_logout, profile_view

urlpatterns = [
    path('admin/', admin.site.urls),

    path('register/', register_view),
    path('login/', auth_login),
    path('logout/', auth_logout),
    path('profile/', profile_view),
    path('captcha/', include('captcha.urls')),
    
    path('product_list/', product_list),
    path('product_list/<int:id>/', product_detail),

    path('books/', book_list),
    path('books/<int:id>/', book_detail),
    path('books/<int:id>/update/', update_book),
    path('books/<int:id>/delete/', delete_book),
    path('create_book/', create_book),

    path('buyer_list/', buyer_list),

    path('about_me/', about_me),
    path('writers/', writers),
    path('dateTime/', dateTime),

]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
