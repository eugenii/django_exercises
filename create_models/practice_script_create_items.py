import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from problem_book.models import Grade, PhysicsSection, Task, TASK_TYPES_CHOICES

SECTIONS = {
    'mechanics': 'Механика',
    'mkt': "МКТ",
    'el_din': "Электродинамика",
}
grade_7, _ = Grade.objects.get_or_create(number=7)
grade_9, _ = Grade.objects.get_or_create(number=9)
grade_10, _ = Grade.objects.get_or_create(number=10)

for key, name in SECTIONS.items():
    section_obj, _ = PhysicsSection.objects.get_or_create(title=name)  # создание раздела или его возврат если уже есть
    SECTIONS[key] = section_obj

# Создание задач

task_1, _ = Task.objects.get_or_create(    # ! _ - это переменная в которую будет записано значение True or False от get/create
    title='Задача 7_1',
    grade=grade_7,
    defaults={
        'section': SECTIONS['mechanics'],
        'text': 'Запишите формулу средней скорости для трёх равных участков пути и скоростей на них 50, 80, 100 км/ч.',
        'task_type': TASK_TYPES_CHOICES[0][0],
        'completed_count': 12,
        'is_published': True,
        'is_verified': True,
    }
)

task_2, _ = Task.objects.get_or_create(    # ! _ - это переменная в которую будет записано значение True or False от get/create
    title='Задача 7_2',
    grade=grade_7,
    defaults={
        'section': SECTIONS['mechanics'],
        'text': 'Определите вес 32 литров бензина.',
        'task_type': TASK_TYPES_CHOICES[0][0],
        'completed_count': 12,
        'is_published': True,
        'is_verified': True,
    }
)


exercise_9, _ = Task.objects.get_or_create(
    title='Упражнение 9. Кинематика',
    grade=grade_9,
    defaults={
        'section': SECTIONS['mechanics'],
        'text': 'Выполните базовые задания на расчёт ускорения и свободного падения.',
        'task_type': 'exercise',  # Тип: Упражнение
        'is_published': True,
        'is_verified': True,
    }
)

task_9_1, _ = Task.objects.get_or_create(    # ! _ - это переменная в которую будет записано значение True or False от get/create
    title='Задача 9_1',
    grade=grade_9,
    defaults={
        'section': SECTIONS['mechanics'],
        'text': 'Ускорение тела, разогнавшегося до 10 м/с за 0,4 секунды равно...',
        'task_type': TASK_TYPES_CHOICES[1][0],
        'completed_count': 12,
        'is_published': True,
        'is_verified': True,
    }
)

task_9_2, _ = Task.objects.get_or_create(    # ! _ - это переменная в которую будет записано значение True or False от get/create
    title='Задача 9_2',
    grade=grade_9,
    defaults={
        'section': SECTIONS['mechanics'],
        'text': 'Скорость тела, упавшего без начальной скорости с высоты 5 м в момент касания земли..',
        'task_type': TASK_TYPES_CHOICES[1][0],
        'completed_count': 12,
        'is_published': True,
        'is_verified': True,
    }
)

task_10_1, _ = Task.objects.get_or_create(
    title='Задача 10_1',
    grade=grade_10,
    defaults={
        'section': SECTIONS['el_din'],
        'text': 'Сколько электронов имеют суммарный заряд -3,2 пКл?',
        'task_type': TASK_TYPES_CHOICES[0][0],
        'completed_count': 12,
        'is_published': True,
        'is_verified': True,
    }
)

task_9_1.parent_exercise = exercise_9
task_9_1.task_type = 'problem'
task_9_1.save()

task_9_2.parent_exercise = exercise_9
task_9_2.task_type = 'problem'
task_9_2.save()

