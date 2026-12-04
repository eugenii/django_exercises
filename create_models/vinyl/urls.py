from django.contrib import admin
from django.urls import path

from .views import album_list, album_detail, label_list


urlpatterns = [
    path('albums/', album_list),
    path('labels/', label_list),
    path('albums/<int:pk>/', album_detail)
]