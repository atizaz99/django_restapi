from django.urls import path
from .views import ToDoView

# Defining the path

urlpatterns = [
    path('', ToDoView.as_view(), name='todo'),

]