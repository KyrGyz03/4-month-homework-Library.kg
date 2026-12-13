from django.urls import path
from . import views

urlpatterns = [
    path('', views.BookList.as_view()),
    path('books/<int:id>/', views.BookDetail.as_view()),
    path('books/<int:id>/update/', views.UpdateBook.as_view()),
    path('books/<int:id>/delete/', views.DeleteBook.as_view()),
    path('create_book/', views.CreateBook.as_view()),
    path('search/', views.SearchBook.as_view(), name = 'search'),
]