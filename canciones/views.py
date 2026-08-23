from rest_framework import viewsets, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from .models import Cancion
from .serializers import CancionSerializer

class CancionViewSet(viewsets.ModelViewSet):
    queryset = Cancion.objects.all()
    serializer_class = CancionSerializer
    
    # Búsqueda y Ordenamiento exigidos por la guía
    filter_backends = [filters.SearchFilter, filters.OrderingFilter, DjangoFilterBackend]
    search_fields = ['titulo', 'artista', 'genero']
    ordering_fields = ['reproducciones', 'duracion_segundos', 'fecha_lanzamiento']

    # Endpoint personalizado: GET /api/canciones/populares/
    @action(detail=False, methods=['get'])
    def populares(self, request):
        populares = Cancion.objects.filter(reproducciones__gte=1000000).order_by('-reproducciones')
        page = self.paginate_queryset(populares)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        
        serializer = self.get_serializer(populares, many=True)
        return Response(serializer.data)