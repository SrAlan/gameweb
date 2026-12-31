# Juegos desarrollados por Alan

Página de inicio, la biblioteca con todos los juegos: <https://sralan.github.io/gameweb/>

```
index.html   La página de inicio
img/         Tapas (1280 × 720), personajes con fondo transparente, ícono y portada para compartir el enlace
video/       Los clips mudos que corren al pasar el mouse por cada tapa (800 × 450, menos de 1 MB)
antena/      La página de ANTENA:  https://sralan.github.io/gameweb/antena/
mokete/      La página de MOKETE:  https://sralan.github.io/gameweb/mokete/
```

Cada juego tiene su carpeta y su propio `LEEME.md`. **No renombrar esas carpetas**: su nombre es el enlace que ya está compartido.

## Sumar un juego

1. Poner la tapa en `img/`, de 1280 × 720, con el logo del juego adentro.
2. En `index.html`, copiar un `<li class="game">` entero y cambiarle la tapa, el nombre, la descripción, las etiquetas y el enlace.
   El enlace puede ser una carpeta de acá (`href="otro-juego/"`) o una página de cualquier otro lado (`href="https://…"`).
3. El personaje (`class="who"`) y el clip (`<video>`) son opcionales: si no hay, se borran esas líneas.
4. Los colores salen de `--card`, `--text`, `--soft`, `--go`, `--on-go` y `--tag`. Sin tocarlos, la tarjeta queda oscura con el botón amarillo.

Para verla antes de subirla: `python serve.py` y abrir <http://localhost:8000/>.
