from django.urls import path
from .views import *


urlpatterns = [
    path('', computer_list, name='computer-list'),  # HOME = LIST
    path('create/', computer_create, name='computer-create'),
    path('detail/<int:pk>/', computer_detail, name='computer-detail'),
]