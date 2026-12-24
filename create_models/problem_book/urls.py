from django.urls import path

from . import views

app_name = 'problem_book'

urlpatterns = [
    path('tasks/', views.TaskListAPIView.as_view(), name='task_list'),
    path('tasks/<int:pk>/', views.TasksDetailAPIView.as_view(), name='task_detail'),
    path('tasks/<int:pk>/', views.TasksDetailAPIView.as_view(), name='task_detail'),
    # path('tasks/', views.tasks, name='task_list'),
    # path('tasks/<int:pk>/', views.task_detail, name='task_detail'),
]
