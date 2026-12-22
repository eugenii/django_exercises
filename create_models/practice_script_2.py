import os
import json

import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from problem_book.models import Task
from problem_book.serializers import TaskSerializer

tasks = Task.objects.all()

serializer = TaskSerializer(tasks, many=True)

res = json.dumps(serializer.data, ensure_ascii=False, indent=2)

print(res)

data = {
    "title": "Задача 10_3",
    "text": "В чём измеряется напряженнсоть поля?",
    "task_type": "problem",
    "completed_count": 12,
    "is_published": True,
    "is_verified": True,
    "grade": 3,
    "section": 3
  }

serializer = TaskSerializer(data=data)
if not serializer.is_valid():
    print(serializer.errors)
else:
    serializer.save()