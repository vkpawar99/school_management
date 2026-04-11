from django.shortcuts import render
from rest_framework.generics import CreateAPIView , ListCreateAPIView
from django_filters.rest_framework import DjangoFilterBackend
from .models import User
from .serializer import UserSerializer
# Vkpawar@1007


class UserListCreateView(ListCreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    filter_backends = [DjangoFilterBackend]

    filterset_fields ={
                        "id":["exact"],
                        "username":["icontains","startswith","endswith","exact"]
                      }
    



        
