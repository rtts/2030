from ckeditor.fields import RichTextField
from django.db import models

class Project(models.Model):
    title = models.CharField('titel', max_length=255)
    slug = models.SlugField('slug', help_text='korte identifier voor gebruik in URLs', unique=True)
    by = models.CharField('door', max_length=255, blank=True)
    image = models.ImageField('afbeelding', blank=True)
    description = RichTextField('beschrijving', blank=True)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['title']
        verbose_name_plural = 'Projecten'

class Config(models.Model):
    TYPES = [
        (10, 'Tekst links'),
        (20, 'Tekst rechts'),
        (90, 'Footer'),
    ]

    parameter = models.PositiveIntegerField(choices=TYPES, unique=True)
    content = RichTextField('inhoud', blank=True)
    image = models.ImageField('afbeelding', blank=True)

    def __str__(self):
        return "{}. {}".format(self.parameter, self.get_parameter_display())

    class Meta:
        verbose_name = 'Parameter'
        ordering = ['parameter']
