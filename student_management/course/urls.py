from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import *

router = DefaultRouter()
router.register(r'course', CourseViewSet, basename='course')

urlpatterns = [
    path('schema/course/', CourseSchemaAPIView.as_view(), name='schema'),
    path('', include(router.urls))
]
 