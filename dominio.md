# Mi dominio

**Entidad principal:** Canción (canciones)  
**Descripción:** Representa un track o canción dentro de un catálogo musical digital para gestión de reproducciones y metadatos.  

**Campos:**

| Campo | Tipo Django | Restricciones de negocio |
| :--- | :--- | :--- |
| `titulo` | CharField | max 200 chars, mínimo 2 chars |
| `artista` | CharField | max 150 chars, no puede ser 'Desconocido' |
| `genero` | CharField | max 50 chars |
| `duracion_segundos` | IntegerField | Debe estar entre 30 y 900 segundos |
| `reproducciones` | IntegerField | Valor entero mayor o igual a 0 |
| `es_explicita` | BooleanField | Por defecto False |
| `fecha_lanzamiento` | DateField | Requerido |
| `fecha_creacion` | DateTimeField | auto_now_add=True |

**Reglas de negocio:**
1. El título debe contener al menos 2 caracteres válidos.
2. La duración de la canción debe estar estrictamente entre 30 segundos (mínimo) y 900 segundos (15 minutos).
3. El conteo de reproducciones no puede ser un número negativo.

**Endpoint personalizado que voy a agregar:** `GET /api/canciones/populares/`  
**Qué hace ese endpoint:** Filtra y retorna únicamente las canciones que superen las 1,000,000 de reproducciones en la plataforma, ordenadas de mayor a menor popularidad.