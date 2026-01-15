from django.contrib import admin
from .models import Game

@admin.register(Game)
class GameAdmin(admin.ModelAdmin):
    list_display = ('judul', 'kategori')
    list_filter = ('kategori',)
    search_fields = ('judul',)