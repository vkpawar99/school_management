
from django.urls import path , include
from .views import  UserListCreateView


urlpatterns = [
path('user/',UserListCreateView.as_view()),
]