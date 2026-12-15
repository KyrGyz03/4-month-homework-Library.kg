from django.urls import path
from . import views

urlpatterns = [
    path('buyer_list/', views.BuyerList.as_view()),
    path('cloth_list/', views.ClothList.as_view()),
]