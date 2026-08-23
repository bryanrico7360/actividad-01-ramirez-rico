from rest_framework import serializers
from .models import Cancion

class CancionSerializer(serializers.ModelSerializer):
    # Campo calculado exigido por la guía
    categoria_duracion = serializers.SerializerMethodField(read_only=True)

    class Meta:
        model = Cancion
        fields = [
            'id', 'titulo', 'artista', 'genero', 'duracion_segundos',
            'reproducciones', 'es_explicita', 'fecha_lanzamiento',
            'fecha_creacion', 'categoria_duracion'
        ]
        read_only_fields = ['id', 'fecha_creacion']

    def get_categoria_duracion(self, obj) -> str:
        if obj.duracion_segundos < 180:
            return "Corta"
        elif obj.duracion_segundos <= 300:
            return "Media"
        else:
            return "Larga"

    # Regla de negocio 1: Título mínimo 2 caracteres
    def validate_titulo(self, value):
        if len(value.strip()) < 2:
            raise serializers.ValidationError("El título debe tener al menos 2 caracteres.")
        return value

    # Regla de negocio 2: Duración entre 30 y 900 segundos
    def validate_duracion_segundos(self, value):
        if value < 30 or value > 900:
            raise serializers.ValidationError("La duración debe estar entre 30 y 900 segundos.")
        return value

    # Regla de negocio 3: Reproducciones no negativas
    def validate_reproducciones(self, value):
        if value < 0:
            raise serializers.ValidationError("Las reproducciones no pueden ser un valor negativo.")
        return value