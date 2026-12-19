from django.contrib import admin
from .models import Category, Event


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    search_fields = ('name', 'slug')


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'category',
        'organizer',
        'price',
        'max_capacity',
        'is_active',
    )
    list_filter = ('is_active', 'category')
    search_fields = ('title', 'location')