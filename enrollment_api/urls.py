from django.urls import path, include
from rest_framework import routers
from .views import StudentViewSet

router = routers.DefaultRouter()
router.register(r'enrollment_api', StudentViewSet)

urlpatterns = [
    path('', include(router.urls)),
]