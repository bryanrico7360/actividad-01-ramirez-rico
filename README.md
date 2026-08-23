# API REST de Canciones

## Entidad y Descripción
Entidad principal: **Canción**.  
Esta API gestiona un catálogo digital de canciones, almacenando metadatos como título, artista, género, duración, reproducciones y estado de explicitud.

## Reglas de Negocio Implementadas
1. **Título:** Debe contener al menos 2 caracteres válidos.
2. **Duración:** La duración de la canción debe estar entre 30 y 900 segundos (15 min).
3. **Reproducciones:** No se permiten valores negativos.

## Endpoint Personalizado
- **URL:** `GET /api/canciones/populares/`
- **Descripción:** Filtra las canciones del catálogo que tienen igual o más de 1,000,000 de reproducciones y las devuelve ordenadas descendentemente por popularidad.

## Instrucciones para ejecución en local
1. Activar el entorno virtual e instalar dependencias:
   `pip install -r requirements.txt`
2. Aplicar migraciones:
   `python manage.py migrate`
3. Iniciar el servidor:
   `python manage.py runserver`