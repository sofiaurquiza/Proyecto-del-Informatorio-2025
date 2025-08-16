from django.contrib import admin
from .models import Post, Categoria, Comentario

admin.register(Post)

@admin.register(Post)
class AdminPost(admin.ModelAdmin):
    list_display = ('titulo', 'autor', 'fecha_creacion')

admin.site.register(Categoria)
admin.site.register(Comentario)