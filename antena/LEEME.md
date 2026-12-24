# Web de ANTENA

Página de descarga del juego: <https://sralan.github.io/gameweb/antena/>

```
index.html   La página entera (textos, estilos y código)
img/         Capturas del juego y piezas de su menú (logo, placas, tornillo)
video/       El video de las cachetadas (vertical, 720 × 1280)
```

- **Cambiar la descarga**: en `index.html`, `DRIVE_ID` es el identificador del archivo de Google Drive. Si en Drive
  subís la versión nueva con *Administrar versiones*, el enlace sigue siendo el mismo y no hay que tocar nada.
  El tamaño (76 MB) y la versión están escritos en el texto.
- **Cambiar las capturas**: la lista `SHOTS`. Cada una lleva `img/nombre.webp` (1600 × 900) y `img/mini-nombre.webp`
  (256 × 144).
- **Cambiar el video**: reemplazá `video/cachetadas.mp4` y su portada, `img/video-cachetadas.webp` (720 × 1280).
- **Verla en la computadora**: abrí `index.html`, o `python serve.py` en la carpeta de arriba y entrá a
  <http://localhost:8000/antena/>.
