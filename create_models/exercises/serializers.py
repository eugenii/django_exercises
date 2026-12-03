from rest_framework import serializers
from .models import Track


class TrackSerializer(serializers.ModelSerializer):
    class Meta:
        model = Track
        # Указываем, какие поля модели мы хотим отдавать и принимать в JSON
        fields = ('id', 'title', 'artist', 'duration')
