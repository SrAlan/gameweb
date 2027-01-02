# Web de MOKETE

Página de descarga del juego: <https://sralan.github.io/gameweb/mokete/>

```
index.html   La página entera (textos, estilos y código)
img/         Portada, logo, rivales recortados (rival-*.webp) y las imágenes de las novedades viejas
img/galpon/  Las capturas de hoy, con el galpón de la 1.8.0 (nombre.webp y mini-nombre.webp)
video/       pelea.mp4, con sonido (1600 × 840), y los clips mudos de las novedades viejas
video/galpon/  El clip de cada orden, orden-*.mp4 (880 × 496), y el del galpón (960 × 540)
```

- **Poner la descarga**: en `index.html`, `DRIVE_ID` es el identificador del archivo de Google Drive, lo que va entre
  `/d/` y `/view` en el enlace para compartir. Mientras esté vacío, los botones dicen «Muy pronto» y no llevan a ningún
  lado. El archivo tiene que estar compartido como «Cualquier persona con el enlace».
- **Sacar una versión nueva**: si en Drive la subís con *Administrar versiones*, el enlace no cambia; si es un archivo
  nuevo, como en la 1.4.1, la 1.6.0, la 1.7.0 y la 1.8.0, hay que cambiar también `DRIVE_ID`. En la página, todo sale de
  tres líneas de `index.html`: `RELEASES` (tamaño y fecha de cada versión), `LATEST` (la última) y `ON_DRIVE` (la que tiene
  adentro el archivo de Drive). Mientras las dos no digan lo mismo, la página avisa que la nueva está por subir.
- **Agregar una novedad**: van arriba de todo en la sección `#novedades`, cada una en un `<article class="pair">`; con
  `pair flip` la imagen queda a la derecha. Lo que deja de ser nuevo pasa abajo, con su título
  «Antes, en la 1.3.0» (`<h2 class="before">`). Si son muchas juntas, como las seis leyendas de la 1.5.0, van de a dos en un `<div class="six">`.
- **Cambiar las capturas**: la lista `SHOTS`. Cada una lleva `img/galpon/nombre.webp` (1600 × 900) y, al lado,
  `mini-nombre.webp` (256 × 144). El árbol y las apuestas siguen sueltas en `img/`, porque no muestran el ring.
- **Las novedades viejas no se rehacen**: son la historia del juego y quedan con las imágenes de su versión. Por eso las
  de hoy van en `galpon/` y no las pisan.
- **Agregar una orden a «Gritale algo»**: la lista `ORDERS`, con su clip en `video/galpon/orden-nombre.mp4`. Todos arrancan con los
  dos en guardia y la misma cámara, igual que `img/galpon/video-orden-uno-dos.webp`, que es lo que se ve antes del primer clic.
  «Tirá un combo» no tiene clip propio: muestra cualquiera de los otros combos.
- **Lo que escuchó el juego**: la lista `HEARD`. Son frases de verdad, copiadas de la barra del micrófono de una partida.
- **Los textos sobre combos, rivales y mejoras** salen del juego: `scripts/fight/fight_moves.gd`, `scripts/career/rivals.gd`
  y `scripts/career/skill_tree.gd`.
- **Verla en la computadora**: abrí `index.html`, o `python serve.py` en la carpeta de arriba y entrá a
  <http://localhost:8000/mokete/>.