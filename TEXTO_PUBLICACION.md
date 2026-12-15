# Laberinto y Sudoku · Propuesta para revisión de Francisco

## Instagram

¿Qué tiene en común borrar un dígito del Sudoku con regresar por un pasillo sin salida?

En el laberinto se vuelve a la última bifurcación con una ruta por explorar. En el Sudoku se borra el dígito que impide completar el tablero y se prueba otro.

Con la búsqueda en profundidad se visitaron 353 celdas y se obtuvo una ruta de 166 pasos. En el Sudoku se registraron 37.652 intentos y 4.157 retrocesos.

#Recursividad #ReoxLab #Python #Sudoku

## Threads

Para llenar 51 casillas del Sudoku se hicieron 37.652 intentos. De los dígitos que se llegaron a escribir, se borraron 4.157. ¿Cómo cambiaría el número de retrocesos si se eligiera primero la casilla con menos opciones?

#Sudoku #ReoxLab

## Facebook

¿Se obtiene el camino más corto al explorar un pasillo hasta el final y retroceder cuando se llega a un muro?

En este laberinto se visitaron 353 celdas con la búsqueda en profundidad recursiva y se obtuvo un camino de 166 pasos. En cambio, con la búsqueda en anchura se examinaron 510 celdas y se obtuvo un camino de 70 pasos.

En el Sudoku también se puede deshacer una elección. Un dígito puede cumplir las reglas en su casilla y dejar otra sin opciones. Para completar el tablero se hicieron 37.652 intentos y se borraron 4.157 dígitos.

## YouTube

### Título

¿Cómo se resuelven un laberinto y un Sudoku con recursividad? | Python

### Descripción

En la búsqueda en profundidad (DFS) se explora una rama y, si se agotan las opciones, se regresa a la bifurcación anterior. Para el laberinto de 21 × 25 celdas y semilla 12229 se registraron 353 pisadas y se obtuvo una ruta de 166 pasos.

En el Sudoku se recorrieron las casillas vacías por filas. Se contó un intento por cada dígito probado, incluso si se descartó antes de escribirlo. De los 37.652 intentos, 4.157 requirieron borrar un dígito ya colocado.

Código completo de los dos problemas en [calculo.py](./calculo.py).

## X

¿Qué tienen en común un laberinto y un Sudoku? Cuando se agotan las opciones, se deshace la última elección. En el laberinto se visitaron 353 celdas para obtener una ruta de 166 pasos. En el Sudoku se hicieron 37.652 intentos y 4.157 retrocesos. #ReoxLab
