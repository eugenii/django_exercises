from django.contrib import admin
from django.urls import path

from . import views

app_name = 'vinyl'

urlpatterns = [
    path('albums/', views.album_list, name='album-list'),
    path('albums/<int:pk>/', views.album_detail, name='album-detail'),
    path('labels/', views.label_list, name='label-list'),
]