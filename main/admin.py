from django.contrib import admin

from .models import Project


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'title_ru', 'technologies', 'github_link', 'demo_link')
    search_fields = (
        'title',
        'title_ru',
        'description',
        'description_ru',
        'technologies',
        'technologies_ru',
    )
    list_filter = ('technologies',)
    fieldsets = (
        ('English Content', {
            'fields': ('title', 'description', 'technologies'),
        }),
        ('Russian Content', {
            'fields': ('title_ru', 'description_ru', 'technologies_ru'),
        }),
        ('Links & Media', {
            'fields': ('github_link', 'demo_link', 'image', 'image_ru'),
        }),
    )
