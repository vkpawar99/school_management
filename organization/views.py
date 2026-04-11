from django.shortcuts import render
from rest_framework import status
from rest_framework.response import Response
from rest_framework.generics import ListCreateAPIView
from .models import School ,AcademicYear , StudentAcademic , SchoolClass 
from .serializer import SchoolSerializer , AcademicYearSerializer , StudentSerializer ,SchoolClassSerializer
# Create your views here.


class SchoolListCreateView(ListCreateAPIView):
    queryset = School.objects.all()
    serializer_class = SchoolSerializer


class AcamdemicYearListCreateView(ListCreateAPIView):
    queryset = AcademicYear.objects.all()
    serializer_class = AcademicYearSerializer

class StudentAcademicListCreateView(ListCreateAPIView):
    queryset = StudentAcademic.objects.all()
    serializer_class = StudentSerializer

    def create(self, request , *args , **kwargs):
        is_many = isinstance(request.data , list)

        serializer = self.get_serializer(
            data = request.data,
            many = is_many
        )
        serializer.is_valid(raise_exception = True)
        serializer.save()
        return Response(serializer.data , status = status.HTTP_201_CREATED)

class SchoolClassListCreateView(ListCreateAPIView):
    queryset = SchoolClass.objects.all()
    serializer_class = SchoolClassSerializer  


