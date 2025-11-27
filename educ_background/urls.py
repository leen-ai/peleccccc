from django.urls import path
from . import views

urlpatterns = [
    path('main/', views.main, name="main"),
    path('records/', views.view_records, name="records"),
]