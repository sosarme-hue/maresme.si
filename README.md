# maresme.si

Portal del Maresme (ES / CA / EN). La portada (`index.html`) es el diseño de Alex tal cual; cada municipio tiene su página en `/<municipio>/`.

- `_gen/towns/<slug>.json`: ficha del municipio (historia, qué ver, restaurantes, alojamiento, negocios). Datos de negocios: Google Maps (nota y nº de opiniones).
- `python3 _gen/photos.py <slug>`: descarga las fotos de Wikimedia Commons a `img/<slug>/` y guarda autor y licencia.
- `python3 _gen/build.py`: genera `/<slug>/index.html`, `/<slug>/logo.svg` y `municipios.js` (enlaces desde la portada).
- Cada lunes: `python3 _gen/fetch_agenda.py && python3 _gen/build.py` (Agenda cultural de Catalunya, datos abiertos).
- Se publica desde `main` en Hostinger, carpeta `site/` de maresme.si.
