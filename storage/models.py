from django.db import models
from random import gauss

class Quote(models.Model):
    content = models.TextField('Содержимое')
    number_of_likes = models.IntegerField('Количество лайков', default=0)
    number_of_views = models.IntegerField('Количество просмотров', default=0)
    weight = models.FloatField('Вес', default=gauss(5, 2))
    source = models.TextField('Источник')
    date = models.DateTimeField('Дата и время публикации')

    def __str__(self):
        return f'{self.content} - {self.source}'
    
    class Meta:
        verbose_name = 'Цитата'
        verbose_name_plural = 'Цитаты'


    