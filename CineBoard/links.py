from django.urls import path
from . import views

urlpatterns = [
    path('home/', views.Home.as_view(), name = 'home'),
    path('home/<int:id>/', views.MovieDetail.as_view(), name='movie_detail'),
    path('movie_search/', views.SearchMovie.as_view(), name='movie_search'),
    path('home/<int:id>/update/', views.UpdateMovie.as_view(), name='update_movie'),
    path('home/<int:id>/delete/', views.DeleteMovie.as_view(), name='movie_delete'),
    path('comments/add/', views.AddCommentView.as_view(), name='add_comment'),
    path('add_movie/', views.AddMovie.as_view(), name = 'addmovie')
]