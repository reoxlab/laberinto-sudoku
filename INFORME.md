# Laberinto y Sudoku v1.0.0

Se verificó el HEAD de producción `0ad2bb0c36ab26f48cab08039f9b0ee6ecc0f5b8` en la rama `dev`. El commit siguiente incorpora únicamente este informe. Se obtiene su identificador con `git rev-parse HEAD`, ya que incluirlo en el propio archivo cambiaría el hash.

## Verificación del máster

Se ejecutó `python3 -m pytest -q` con resultado `5 passed`. El MD5 de `video/laberinto-sudoku-9x16-v100.mp4` es `a6b7c5234ac48f98139c17e73b4ccb6c`.

Se obtuvo la siguiente salida de ffprobe para ambas pistas.

```
stream|codec_name=h264|width=1080|height=1920|r_frame_rate=30/1|duration=45.000000|nb_frames=1350
stream|codec_name=aac|sample_rate=48000|channels=2|r_frame_rate=0/0|duration=45.000000|nb_frames=2111
```

La música se sintetizó en `musica.py` y se ofrece bajo CC0 1.0. Con el filtro volumedetect de FFmpeg sobre el AAC se midieron −20,0 dB de volumen medio y −6,2 dB de máximo, sin recorte.

Se leyeron los fotogramas de 0, 6, 22, 30, 39 y 43,5 s del MP4. Se comprobó el desplazamiento entre los dos primeros cuadros y el cambio a vino en el cuadro 1260, contando desde cero. Se extrajo la portada en 30,0 s. El panel fijo reproduce cinco líneas de la función recursiva del Sudoku entre 20 y 24 s.

## Mediciones

Se ejecutó `python3 calculo.py`. En la Tabla 1 se comparan las pisadas y los pasos de la ruta desde la esquina superior izquierda hasta la inferior derecha. Se generó la matriz de 21 × 25 celdas con la semilla 12229 y 40 bucles del proyecto base.

Tabla 1. Resultados de la corrida local.

| Método | Pisadas | Pasos de la ruta |
|---|---:|---:|
| Búsqueda en profundidad (DFS) recursiva | 353 | 166 |
| Mano derecha | 325 | 110 |
| Búsqueda en anchura (BFS) | 510 | 70 |
| A* | 454 | 70 |

En la Tabla 1 se observa que BFS y A* obtuvieron la misma longitud. En DFS se contó cada celda al entrar por primera vez, en orden sur, norte, oeste y este. Se animaron también los retornos. La mano incluye visitas repetidas, mientras que en BFS y A* se cuentan extracciones válidas. La longitud cuenta aristas. Las dos medidas se alternan cada 1,5 s.

Con las 51 vacantes de `PUZZLE` se registraron 37.652 intentos y 4.157 retrocesos en 0,009 s, redondeados al milisegundo. El tiempo depende del equipo y se omitió en pantalla. Se contó cada candidato probado del 1 al 9 y cada borrado posterior a una llamada fallida. Se aceleraron las trazas para ajustarlas a la duración.

Como control independiente, se reprodujo la estadística del proyecto base con su DFS iterativo. Entre las semillas 0 y 19.999 la mano obtuvo el mínimo único en 12.996 casos de 20.000 (64,98 %). Este control se excluyó del vídeo. Se conservan los datos y el resumen en `medidas/`.

## Reproducción y alcance

Se usó Python 3 del sistema con NumPy, Pillow y pytest. Para reproducir el lote se ejecuta `python3 -c 'from laberinto.stats import corrida; corrida(procesos=1, guardar="medidas/base")'`. Para reconstruir el MP4 y la portada se ejecuta `python3 render.py` con FFmpeg en la ruta del sistema. Se usó Pillow para dibujar directamente los cuadros sin ventana gráfica. Se incluyó Montserrat y se reservó DejaVu Sans Mono para el código.

El encabezado y la pastilla siguen la ubicación prioritaria del encargo, dentro de la franja superior que la guía general recomienda dejar libre. Se dejó el enlace a `calculo.py` relativo al repositorio porque solo se verificó el remoto privado. Para YouTube queda pendiente una URL pública comprobada. El texto para X tiene 254 caracteres.

Los textos quedan sujetos a revisión de Francisco. No se crearon repositorios públicos ni se programaron publicaciones. Los crons se reservan al agente principal según el SPEC, para el 1 de marzo de 2027 a las 19:00 (Facebook y YouTube) y 19:15 (X), y el 29 de marzo a las 19:00 (Instagram y Threads), hora de Ciudad de México.
