from django.contrib import admin

from .models import Prompt, Rating, Favorite


class PromptAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'language', 'created_at')
    list_filter = ('categories', 'author', 'language', 'created_at')
    search_fields = ('title', 'content')
    filter_horizontal = ('categories',)


admin.site.register(Prompt, PromptAdmin)
admin.site.register(Rating)
admin.site.register(Favorite)
