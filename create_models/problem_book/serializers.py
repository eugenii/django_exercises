from rest_framework import serializers
from .models import Grade, PhysicsSection, Task


class GradeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Grade
        fields = '__all__'


class PhysicsSectionSerializer(serializers.ModelSerializer):
    class Meta:
        model = PhysicsSection
        fields = '__all__'


class TaskSerializer(serializers.ModelSerializer):

    def validate(self, data):
        is_verified = data.get(
            'is_verified',
            self.instance.is_verified if self.instance else False
        )
        is_published = data.get(
            'is_published',
            self.instance.is_published if self.instance else True  # в модели default=True
        )
        if not is_verified and is_published:
            raise serializers.ValidationError('Нельзя опубликовать непроверенную задачу')
        return data
    
    class Meta:
        model = Task
        fields = '__all__'

# Добавь в TaskSerializer метод validate(self, data) со следующим бизнес-правилом: 
# нельзя опубликовать задачу (is_published=True), если она ещё не проверена (is_verified=False).