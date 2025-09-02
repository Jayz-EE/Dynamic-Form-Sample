from django.shortcuts import render
from rest_framework import viewsets
from .models import AcademicTerm
from .serializers import AcademicTermSerializer

# Create your views here.
class AcademicTermViewSet(viewsets.ModelViewSet):
    queryset = AcademicTerm.objects.all()
    serializer_class = AcademicTermSerializer

    def get_queryset(self):
        return self.queryset.order_by('-id')
