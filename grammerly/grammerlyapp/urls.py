from django.urls import path
from .views import *

urlpatterns = [
    path('home/', GrammarcheckView.as_view()),
    path('markdown/<int:id>', display)   
]