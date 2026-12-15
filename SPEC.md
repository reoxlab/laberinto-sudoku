# SPEC — Laberinto y Sudoku v1.0.0

## Contexto

Vídeo Reox Lab de la serie «Piensa recursivo» (5 artículos en
reoxlab.com, 2 por semana): cubre 2 problemas de la Familia 3
(Backtracking): el laberinto y el Sudoku. El artículo F3
(Backtracking) sale el MISMO DÍA, lun 29 mar 2027 19:30, tras
publicar este vídeo (19:00) y `hanoi` (25 mar).

Referencia interna (SOLO en SPEC/README internos, NUNCA en el vídeo
ni en el texto de publicación): serie «Piensa recursivo», plan
`~/workspace/reoxlab/plan-videos-recursividad.md` (§4, V9; §3).
Sin reel original: laberinto y Sudoku son problemas clásicos de
backtracking; no hay autor a acreditar ni enlace al original.

Proyecto base en Magi: `/home/reox/reoxlab/proyectos/laberinto-busqueda`
(rama `dev`, Gitea `fpena/laberinto-busqueda`; SIN repo GitHub
espejo): generador de laberintos (Prim / backtracker / hunt),
semilla 12229, laberinto 21×25, figuras en `out/`. El proyecto
NO tiene vídeo, ni SPEC de vídeo, ni render. El trabajo nuevo es:
SPEC de vídeo + solucionador DFS RECURSIVO + solucionador Sudoku +
render 1080×1920 + verificación.

Repo del vídeo: Gitea privado `fpena/laberinto-sudoku` + GitHub
público `reoxlab/laberinto-sudoku`, rama `dev`. **SIN CREAR
todavía: los repos se crean cuando llegue el turno de este vídeo
en la cola; cada repo nuevo necesita el sí expreso de Francisco
DESPUÉS de su aviso de control de riesgo (la aprobación general
de la serie NO sustituye esos síes por repo).** La construcción
de este vídeo fue autorizada por Francisco el 8 dic 2026 10:24
(con solucionador DFS recursivo nuevo + Sudoku).
**Publicación: lunes 29 de marzo de 2027, 19:00 CST, en las
5 redes** (Facebook, Instagram, Threads, YouTube, X).

## Cifras medidas (re-medir en el repo, no imponer)

El equipo RE-MIDE cada cifra dentro de su propio repo antes de
verificar el render. Las cifras de abajo son la referencia de las
corridas de Magi del 8 dic 2026; el vídeo publica las de su propia
corrida de verificación.

- Laberinto (generador del proyecto base, semilla 12229, 21×25,
  orden de vecinos Sur-Norte-Oeste-Este): mano 325 pisadas /
  camino 110; BFS 510 / 70; A* 454 / 70.
- **DFS RECURSIVO (medido 8 dic 2026): 353 pisadas / camino 166.**
  OBLIGATORIO: implementar el DFS como función recursiva (se
  llama a sí misma, retroceso al retornar), con el mismo orden de
  vecinos, y RE-MEDIR las pisadas en el repo del vídeo. **NO
  reutilizar el 371 pisadas / camino 158 del DFS ITERATIVO del
  proyecto base** (`resolver_dfs` usa pila explícita `while pila:`,
  no es recursivo): es otra implementación y su cifra no puede
  presentarse como «DFS recursivo».
- Estadística en 20.000 laberintos (proyecto base): la mano gana
  en pisadas el 64,98 %.
- Sudoku clásico 9×9 (51 celdas vacías): resuelto, 37.652
  intentos, 4.157 retrocesos, 0,038 s. El puzzle se FIJA en el
  repo (el clásico medido aquí, u otro que el equipo fije y
  re-mida); el vídeo publica las cifras de su propia corrida.

## Entrega

- Vídeo: `laberinto-sudoku-9x16-v100.mp4`, **45,0 s exactos**,
  1080×1920, 30 fps, h264, **con pista de audio real**
  (música propia CC0 1.0, sin voz genérica, sin narración).
- Español en pantalla, valores adimensionales,
  **una cifra por plano**. Coma decimal siempre.
- Sin leyenda de crédito al autor original en el vídeo (no hay
  autor: problemas clásicos).
- Toda función lleva comentario/docstring en español (qué hace,
  parámetros, qué devuelve, lo no obvio).
- Tests en verde (pytest del proyecto).
- Commit en `dev` + push a `origin/dev`. Informe con HEAD, tests,
  md5 del vídeo y números medidos.

## Esqueleto maestro (45 s, guía de marca §2.3)

Capas fijas: logo v2 (gráfico, no solo texto) en cabecera desde el
fotograma 0 junto a `REOX LAB`; pastilla «Simulado con Python»
bajo la cabecera (y ≈ 130–200, NUNCA en la franja inferior);
simulación a cuadro completo 9:16; música propia CC0; zonas seguras
libres. Paleta: vino `#80001E`, dorado `#CCA757`, carbón `#131315`;
Montserrat (DejaVu Sans solo para glifos matemáticos).

1. **0–3 s — Gancho:** el punto ya avanzando por el laberinto
   desde el fotograma 0, con la pregunta en grande encima
   (1 línea): «¿Probar y retroceder hasta salir?». Cero código.
2. **3–10 s — Referencia:** el laberinto (semilla 12229): el
   punto avanza y al atascarse vuelve (backtracking visible); se
   señala el retroceso. Una cifra por plano.
3. **10–20 s — Cambio:** la cuadrícula del Sudoku: los dígitos
   se prueban y se borran al fallar; mismo encuadre, misma idea
   («probar y retroceder»).
4. **20–24 s — Núcleo técnico:** sobre la simulación, fragmento
   FIJO de 1–6 líneas clave del código real, letra grande, sin
   recortar. Usar líneas reales del código (p. ej. la llamada
   recursiva del DFS con su retroceso al retornar). El archivo
   completo queda en el repo y enlazado en la descripción.
5. **24–36 s — Contraste:** DFS recursivo frente a mano/BFS/A*
   en el mismo laberinto, misma escala (pisadas y camino); se
   señala que el objeto es el backtracking recursivo, no la
   carrera de 4 algoritmos.
6. **36–42 s — Veredicto:** se responde la pregunta inicial con
   los números MEDIDOS: DFS recursivo 353 pisadas, camino 166;
   Sudoku 37.652 intentos, 4.157 retrocesos. Probar y retroceder
   resuelve los dos.
7. **42–45 s — Tarjeta final (3 s, diseño único):** fondo vino
   `#80001E`, «¡Suscríbete!» en dorado, lema «Ciencia y tecnología
   sin humo» en blanco, `@reoxlab` en dorado. Solo al final.

## Límites y honestidad

- El DFS del vídeo es RECURSIVO (función que se llama a sí
  misma). La cifra 371/158 del proyecto base es de un DFS
  ITERATIVO y NO se usa como cifra de DFS recursivo.
- La comparación mano/DFS/BFS/A* es material de apoyo; el objeto
  del vídeo es el backtracking recursivo, no la carrera.
- El puzzle de Sudoku se fija en el repo; si no es el clásico
  medido aquí, se re-miden intentos, retrocesos y tiempo.

## Render

- Estructura sugerida: `src/laberinto_sudoku/` con el cálculo
  (`laberinto.py`: generador reutilizado del proyecto base +
  solucionador DFS RECURSIVO nuevo con contador de pisadas;
  `sudoku.py`: solucionador con contador de intentos y
  retrocesos) y el render (pygame 2D: cuadrícula del laberinto
  con el punto que avanza y retrocede + cuadrícula del Sudoku
  con dígitos que se prueban y se borran; la simulación llena el
  cuadro 9:16). Música: sintetizar pista propia CC0 1.0 o
  reutilizar `soundtrack()` de `pong-ia/render.py`.
- Modelo de construcción: todo en Skynet (agy en Skynet construye y
  renderiza directo; el piloto a Magi se abandonó el 8 dic 2026). El proyecto base vive en Magi.
- Añadir/actualizar tests: laberinto con semilla 12229
  reproducible; DFS recursivo 353 pisadas / camino 166 (medidos
  por la implementación recursiva del repo); Sudoku resuelto con
  37.652 intentos y 4.157 retrocesos (o las cifras del puzzle
  fijado); duración 45,0 s; 1080×1920; 30 fps; pista de audio
  presente; primer fotograma con el punto avanzando; tarjeta
  final solo en los últimos 3 s; sin texto «Inspirado en» en
  ningún fotograma.

## Verificación antes de entregar

- `ffprobe`: 1080×1920, 30 fps, 45,0 s, pista de audio presente.
- Fotogramas leídos: t≈0 (gancho en movimiento), t≈6
  (referencia, laberinto), t≈22 (núcleo técnico), t≈30
  (contraste DFS/mano/BFS/A*), t≈39 (veredicto), t≈43,5
  (tarjeta).
- `md5sum` del vídeo anotado en el informe.
- `git log --oneline -3` y `git status` limpio tras el push;
  HEAD = origin/dev.
- Crons (SOLO tras verificar, los crea el agente principal):
  IG/Threads el 29 mar 19:00; FB/YT programar el 1 mar 19:00;
  X programar el 1 mar 19:15.
