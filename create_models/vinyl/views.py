from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.response import Response
from rest_framework.decorators import api_view

from .models import Album, Genre, Label
from .serializers import AlbumSerializer, GenreSerializer, LabelSerializer

@api_view(['GET', 'POST'])
def album_list(request):
    """Вывод всех альбомов и запсь нового альбома в базу."""
    if request.method == 'GET':
        albums = Album.objects.all()
        serializer = AlbumSerializer(albums, many=True)
        return Response(serializer.data)
    # Если пришел POST.
    serializer = AlbumSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
def label_list(request):
    """Возвращает список всех лейблов."""
    if request.method == 'GET':
        labels = Label.objects.all()
        serializer = LabelSerializer(labels, many= True)
        return Response(serializer.data)

@api_view(['GET', 'PATCH', 'DELETE'])
def album_detail(request, pk):
    """Получает отдельный альбом по id, изменяет и удаляет отдельный альбом."""
    album = get_object_or_404(Album, pk=pk)
    if request.method =='GET':
        serializer = AlbumSerializer(album)
        return Response(serializer.data)
    if request.method == 'PATCH':
        serializer = AlbumSerializer(
            album,
            data=request.data,
            partial=True,
        )
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    album.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)