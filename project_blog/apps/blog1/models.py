from django.db import models
from django.contrib.auth.models import User

class Categoria(models.Model):
    nombre = models.CharField( max_length=50, null=False, blank=False, verbose_name="Nombre de la Categoría")
    
    def __str__(self):
        return self.nombre

class Meta:
    db_table = "Categorias"
    verbose_name = "CCategoria"
    verbose_name_plural = "Categorias"
    ordering = ["id"]

class Post(models.Model):
    autor = models.ForeignKey(User, on_delete=models.CASCADE)
    titulo = models.CharField(max_length=100, null=False, blank=False,verbose_name="Título")
    contenido = models.TextField(null=False, blank=False, verbose_name="Contenido del Post")
    imagen = models.ImageField( null=True, blank=True,upload_to="media/posts", verbose_name="Imagen del Post")
    fecha_creacion = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de Creación")
    categoria = models.ForeignKey(Categoria, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="Categoría")

    def __str__(self):
        return self.titulo

class Meta:
    db_table = "comentario"
    verbose_name = "Comentario"
    verbose_name_plural = "Comentarios"
    ordering = ['-fecha_creacion']

class Comentario(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comentarios')
    autor = models.ForeignKey(User, on_delete=models.CASCADE) 
    contenido = models.TextField(verbose_name="Comentario")
    fecha_creacion= models.DateTimeField(auto_now_add=True, verbose_name="Fecha de Creación")
    def __str__(self):
        return f"Comentario de {self.autor.username} - {self.contenido[:20]}"