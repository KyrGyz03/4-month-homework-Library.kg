from django.urls import path
from . import views

urlpatterns = [
    path('buyer_list/', views.BuyerList.as_view()),
]