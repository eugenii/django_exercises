from rest_framework import status
# from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.views import APIView

from django.shortcuts import get_object_or_404

from .models import Task
from .serializers import TaskSerializer


# Варинат № 2 на классах APIView
class TaskListAPIView(APIView):
    def get(self, request):
        tasks = Task.objects.filter(is_published=True)
        serializer = TaskSerializer(tasks, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = TaskSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class TasksDetailAPIView(APIView):
    def get(self, request, pk):
        task = get_object_or_404(Task, pk=pk)
        serializer = TaskSerializer(task)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def patch(self, request, pk):
        task = get_object_or_404(Task, pk=pk)
        serializer = TaskSerializer(
            task,
            data=request.data,
            partial=True,
        )
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        task = get_object_or_404(Task, pk=pk)
        task.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

# Вариант № 1 на view функциях
# @api_view(['GET', 'POST'])
# def tasks(request):
#     if request.method == "GET": 
#         tasks = Task.objects.filter(is_published=True)
#         serializer = TaskSerializer(tasks, many= True)
#         return Response(serializer.data, status=status.HTTP_200_OK)
#     serializer = TaskSerializer(data=request.data)
#     if serializer.is_valid():
#         serializer.save()
#         return Response(serializer.data, status=status.HTTP_201_CREATED)
#     return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# @api_view(['GET', 'PATCH', 'DELETE'])
# def task_detail(request, pk):
#     task = get_object_or_404(Task, pk=pk)
#     if request.method == 'GET':
#         serializer = TaskSerializer(task)
#         return Response(serializer.data, status=status.HTTP_200_OK)
#     if request.method == 'PATCH':
#         serializer = TaskSerializer(
#             task,
#             data=request.data,
#             partial=True
#         )
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_200_OK)
#         else:
#             return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
#     task.delete()
#     return Response(status=status.HTTP_204_NO_CONTENT)
    
