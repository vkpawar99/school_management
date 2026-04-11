from django.urls import path 
from .views import SchoolListCreateView ,AcamdemicYearListCreateView , StudentAcademicListCreateView , SchoolClassListCreateView


urlpatterns = [
    path('' , SchoolListCreateView.as_view()),
    path('academic_year/',AcamdemicYearListCreateView.as_view()),
    path('student_academic_record/' ,StudentAcademicListCreateView.as_view() ),
    path('classes/' ,SchoolClassListCreateView.as_view()),
    
]