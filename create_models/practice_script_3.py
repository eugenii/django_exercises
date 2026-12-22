import os
import json

import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()


from problem_book.models import Task
from problem_book.serializers import TaskSerializer

print('Введите id задачи:')
task_id = int(input())
request_url = django.urls.reverse('problem_book:task_detail', kwargs={'pk': task_id})

task = Task.objects.get(id=task_id)
serializer = TaskSerializer(task)

print(f'URL: {request_url}')
print(json.dumps(serializer.data, indent=True, ensure_ascii=False))