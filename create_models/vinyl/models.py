from django.db import models


class Label(models.Model):
    """Модель лейбла звукозаписи."""
    name = models.CharField('Лейбл', max_length=100)
    country = models.CharField('Страна', max_length=50, default='UK') 

    class Meta:
        verbose_name = 'лейбл'
        verbose_name_plural ='Лейблы'

    def __str__(self):
        return f'{self.name} ({self.country})'


class Genre(models.Model):
    """Модели муз. жанров."""
    name = models.CharField('Жанр', max_length=50)

    class Meta:
        verbose_name = 'жанр'
        verbose_name_plural ='Жанры'

    def __str__(self):
        return f'{self.name[:30]}'


class Album(models.Model):
    """Модель альбома."""
    title = models.CharField('Название альбома', max_length=200)
    artist = models.CharField('Исполнитель', max_length=150)
    release_year = models.PositiveIntegerField('Год выпуска')
    label = models.ForeignKey(
        Label,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='albums'
    )
    genre = models.ManyToManyField(Genre, related_name='albums')

    class Meta:
        verbose_name = 'альбом'
        verbose_name_plural = 'Альбомы'

    def __str__(self):
        return f'{self.title} ({self.release_year})'