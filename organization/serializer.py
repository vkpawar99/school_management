from rest_framework import serializers
from .models import School ,AcademicYear , StudentAcademic , SchoolClass


class SchoolSerializer(serializers.ModelSerializer):

    class Meta:
        model = School
        fields = "__all__"



class AcademicYearSerializer(serializers.ModelSerializer):
    class Meta:
        model = AcademicYear
        fields = "__all__"


class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = StudentAcademic
        fields = "__all__"


class SchoolClassSerializer(serializers.ModelSerializer):
    class Meta:
        model = SchoolClass
        fields = "__all__"