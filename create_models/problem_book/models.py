from django.db import models

TASK_TYPES_CHOICES = [
    ('problem', 'Задача'),
    ('exercise', 'Упражнение'),
    ('rgr', 'РГР'),
    ('lab', 'Практическая работа'), 
]


class Grade(models.Model):
    """"Модель класса изучения."""

    number = models.PositiveSmallIntegerField(verbose_name='Номер')

    class Meta:
        verbose_name = "класс"
        verbose_name_plural = "Классы"
        ordering = ['number']

    def __str__(self) -> str:
        return f"{self.number} класс"


class PhysicsSection(models.Model):
    """Раздел физики."""

    title = models.CharField(max_length=100, default="Механика")

    class Meta:
        verbose_name = "раздел физики"
        verbose_name_plural = 'Разделы'
        ordering = ["title"]

    def __str__(self)-> str:
        return self.title


class Task(models.Model):
    """Задание. Разные типы и классы."""

    title = models.CharField("Заголовок", max_length=100)

    text = models.TextField()

    grade = models.ForeignKey(
        Grade,
        on_delete=models.SET_NULL,
        null=True,
        verbose_name="Класс",
        related_name='tasks'
    )

    section = models.ForeignKey(
        PhysicsSection,
        on_delete=models.CASCADE,
        null=True,
        verbose_name="Раздел",
        related_name='tasks'
    )

    task_type = models.CharField(
        max_length=100,
        choices=TASK_TYPES_CHOICES,
        verbose_name="Тип задания",
        default=TASK_TYPES_CHOICES[0][0]
    )

    parent_exercise = models.ForeignKey(
        "self",
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='subtasks'
    )

    completed_count = models.PositiveIntegerField(verbose_name="Количество выполнений", default=0)

    created_at = models.DateTimeField(auto_now_add=True)

    is_published = models.BooleanField(verbose_name="Опубликовано", default=True)

    is_verified = models.BooleanField(verbose_name="Проверено", default=False)

    class Meta:
        verbose_name = "задание"
        verbose_name_plural = "Задания"
        ordering = ["title"]

    def __str__(self):
        return f"({self.grade}) {self.section}: {self.title}"

