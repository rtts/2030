from django.contrib import admin
from django.utils.text import Truncator
from django.utils.html import strip_tags
from django.utils.safestring import mark_safe
from .models import Project, Config

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ['title', 'by']
    prepopulated_fields = {'slug': ('title',)}

@admin.register(Config)
class ConfigAdmin(admin.ModelAdmin):
    list_display = ['__str__', 'get_content']
    exclude = ['parameter']

    def get_content(self, obj):
        return mark_safe(strip_tags(Truncator(obj.content).words(50)))
    get_content.short_description = 'Inhoud'

    def has_add_permission(self, request):
        return False

    def has_delete_permission(self, *args, **kwargs):
        return False
