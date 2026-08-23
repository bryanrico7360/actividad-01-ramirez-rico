from django.db import models

class Cancion(models.Model):
    titulo = models.CharField(max_length=200)
    artista = models.CharField(max_length=150)
    genero = models.CharField(max_length=50)
    duracion_segundos = models.IntegerField()
    reproducciones = models.IntegerField(default=0)
    es_explicita = models.BooleanField(default=False)
    fecha_lanzamiento = models.DateField()
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Canción"
        verbose_name_plural = "Canciones"
        ordering = ['-fecha_creacion']

    def __str__(self):
        return f"{self.titulo} - {self.artista}"