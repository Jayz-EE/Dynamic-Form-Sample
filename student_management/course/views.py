from django.shortcuts import render
from rest_framework.generics  import GenericAPIView
from rest_framework import viewsets
from rest_framework.response import Response
from drf_spectacular.generators import SchemaGenerator
from .models import *
from .serializers import CourseSerializer
from utils.choice_field_util import get_choice_fields

# Create your views here.
class CourseViewSet(viewsets.ModelViewSet):
    queryset = AcademicTerm.objects.all()
    serializer_class = CourseSerializer

    def get_queryset(self):
        return self.queryset.order_by('-id')
    
class CourseSchemaAPIView(GenericAPIView):  
    serializer_class = CourseSerializer

    def get(self, request):
        generator = SchemaGenerator()
        schema = generator.get_schema(request=request)
        component_name = CourseSerializer.__name__.replace("Serializer", "")
        course_schema = schema.get('components', {}).get("schemas", {}).get(component_name, {})

        choice_fields = get_choice_fields(Course)

        for field_info in choice_fields:
            field_name = field_info["field_name"]
            if course_schema and 'properties' in course_schema and field_name in course_schema['properties']:
                if field_info["relation_model"]:
                    # ForeignKey: use related model for options
                    related_objects = field_info["relation_model"].objects.all()
                    options = [{"value": obj.pk, "label": str(obj)} for obj in related_objects]
                else:
                    # Non-relational choices
                    options = field_info["choices"] or []

                course_schema['properties'][field_name]['choice_field'] = {
                    "choice_type": "select",
                    "is_multiple": False,
                    "options": options
                }

      
        return Response(course_schema)