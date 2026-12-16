# Blog de penedes.si

Cada tres días se publican 2 posts completos sobre 2 municipios distintos, en castellano, catalán e inglés.
Todos los posts quedan archivados y visibles en /blog/ y los 3 últimos salen en la portada.

## Cómo añadir los posts del día
1. `blog/rotation.json`: `order` es la lista de los municipios con ficha y `next` el índice del siguiente.
   Los dos municipios de la tanda son `order[next]` y `order[(next+1) % len(order)]`. Después, `next = (next + 2) % len(order)`.
2. Crear `blog/posts/AAAA-MM-DD-<municipio>-<tema>.json` por cada post, con estos campos:
   - `date` (AAAA-MM-DD, fecha de Madrid), `slug` (= nombre del archivo sin .json), `town` (slug del municipio)
   - `img`: una foto ya publicada en `img/<municipio>/` (mejor una que no se haya usado en posts anteriores del mismo municipio)
   - `credit`: «Foto: <autor>, Wikimedia Commons, <licencia>» sacado de `towns/<municipio>.img.json`
   - `alt`, `title`, `lead`: objetos {es, ca, en}
   - `body`: {es: [...], ca: [...], en: [...]}; cada elemento es un párrafo; si empieza por "## " es un subtítulo
3. Contenido: 450-650 palabras por idioma, solo datos verdaderos (los de `towns/<municipio>.json`, su directorio
   `dir/<municipio>.txt` y fuentes fiables consultadas en la web). Nada inventado. Cada vuelta a los 41 municipios
   cambia de tema (historia y qué ver, gastronomía, naturaleza y rutas, fiestas y tradiciones, playas o patrimonio, etc.).
4. `python3 -I _gen/blog.py` regenera /blog/, las páginas de los posts y el bloque de la portada.
