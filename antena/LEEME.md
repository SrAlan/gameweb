# Web de ANTENA

Página de descarga del juego: <https://sralan.github.io/gameweb/antena/>

```
index.html   La página entera (textos, estilos y código)
img/         Capturas del juego y piezas de su menú (logo, placas, tornillo)
video/       Los videos: el tráiler (1920 × 1080, el primero del carrusel), el de los obreros y el del final
             (1280 × 720), el de las cachetadas (vertical, 720 × 1280) y los clips mudos obrero-*.mp4 (800 × 450)
```

- **Cambiar la descarga**: en `index.html`, `DRIVE_ID` es el identificador del archivo de Google Drive. Si en Drive
  subís la versión nueva con *Administrar versiones*, el enlace sigue siendo el mismo y no hay que tocar nada.
  El tamaño (59 MB) y la versión están escritos en el texto.
- **Cambiar las capturas**: la lista `SHOTS`. Cada una lleva `img/nombre.webp` (1600 × 900) y `img/mini-nombre.webp`
  (256 × 144). Si es un video, lleva un tercer dato, el nombre del archivo en `video/`, y la imagen es su portada.
- **Las caritas de los drones** (`img/caritas/`) son las texturas del juego (`models/drone/caras`, 24 × 17 píxeles) con
  dos píxeles negros de borde. La página las agranda sin suavizarlas.
- **Agregar un bug raro**: guardá la captura como `img/bugs/nombre.webp` (cualquier tamaño, hasta 1200 de ancho
  está bien) y sumá una línea a la lista `BUGS`: `["nombre", "Título", "Comentario"]`. Salen en ese orden.
- **Cambiar un video**: reemplazá `video/nombre.mp4` y su portada, `img/video-nombre.webp`, del mismo tamaño.
  Los clips `obrero-*` se repiten solos mientras están a la vista, así que conviene que duren pocos segundos.
- **Cambiar los datos de los obreros** (precio, rinde, cada cuánto hacen una pavada): están en la tabla de la sección
  `#obreros`, y en el juego salen de `scripts/workers/worker_spec.gd`.
- **Verla en la computadora**: abrí `index.html`, o `python serve.py` en la carpeta de arriba y entrá a
  <http://localhost:8000/antena/>.
