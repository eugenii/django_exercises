from django.shortcuts import get_object_or_404, render
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Track
from .serializers import TrackSerializer


@api_view(['GET', 'POST'])
def track_list(request):
    # 1. Если пришёл GET-запрос — отдаём все треки из базы
    if request.method == 'GET':
        tracks = Track.objects.all()
        # many=True обязательно, если передаём список объектов, а не один объект!
        serializer = TrackSerializer(tracks, many=True)
        return Response(serializer.data)

    # 2. Если пришёл POST-запрос — создаём новый трек
    if request.method == 'POST':
        # Передаём пришедшие от пользователя данные в сериализатор
        serializer = TrackSerializer(data=request.data)
        # Проверяем данные (ровно как form.is_valid() в обычном Django!)
        if serializer.is_valid():
            serializer.save()  # Сохраняем новый трек в базу
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        # Если данные с ошибкой — возвращаем описание ошибок и статус 400
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
def track_detail(request, pk):
    # Безопасно достаём трек по id (если его нет — DRF сам вернёт красивый JSON с 404)
    track = get_object_or_404(Track, pk=pk)

    # 1. Просмотр одного трека
    if request.method == 'GET':
        serializer = TrackSerializer(track)
        return Response(serializer.data)

    # 2. Полное (PUT) или частичное (PATCH) обновление
    if request.method in ('PUT', 'PATCH'):
        # Если пришёл PATCH — разрешаем обновлять только часть полей
        is_partial = (request.method == 'PATCH')
        serializer = TrackSerializer(
            track, 
            data=request.data, 
            partial=is_partial
        )
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # 3. Удаление трека
    if request.method == 'DELETE':
        track.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)