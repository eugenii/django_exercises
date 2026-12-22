import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()


from problem_book.models import Task

tasks_9 = Task.objects.filter(
    is_published=True,
    is_verified=True,
    grade__number=9,           # обращение к полю number связанной модели Grade
    section__title='Механика'  # обращение к полю title связанной модели PhysicsSection
)
print(tasks_9)

# Запятая внутри .filter() работает как логическое «И» (AND):

# Чтобы получить один конкретный объект (а не список QuerySet), используется .get():

exercise = Task.objects.get(title='Упражнение 9. Кинематика')

# Если ты прописал related_name='subtasks' в models.py:
subtasks = exercise.subtasks.all()

# Если related_name не задан, Django создаёт его сам по шаблону <имя_модели>_set:
# subtasks = exercise.task_set.all()

print(subtasks)

# Для математических расчётов на уровне базы данных импортируем Sum и вызываем .aggregate():

from django.db.models import Sum

# Общая сумма по всем задачам (вернёт словарь {'completed_count__sum': число})
total = Task.objects.aggregate(Sum('completed_count'))
print(total)

# Сумма только по 9 классу (комбинируем filter и aggregate)
total_9 = Task.objects.filter(grade__number=9).aggregate(Sum('completed_count'))
print(total_9)

# Метод .update() применяется сразу ко всему отфильтрованному QuerySet и меняет данные одним SQL-запросом без цикла for:

updated_rows = Task.objects.filter(is_verified=False).update(is_verified=True)
print(f'Обновлено записей: {updated_rows}')