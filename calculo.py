"""Trazas deterministas de búsqueda y retroceso."""
from time import perf_counter
from laberinto.core import (generar_laberinto, vecinos_abiertos, ORDEN_DFS,
                            resolver_mano, resolver_bfs, resolver_astar)

PUZZLE = ('530070000','600195000','098000060','800060003','400803001',
          '700020006','060000280','000419005','000080079')


def dfs(mapa):
    """Recibe la máscara de paredes y devuelve visitas, ruta y eventos de ida y vuelta."""
    vistos, camino, eventos = set(), [], []
    meta = tuple(n-1 for n in mapa.shape)

    def buscar(celda):
        """Explora la celda inédita y devuelve éxito, conservando la ruta solo al llegar."""
        vistos.add(celda)
        camino.append(celda)
        eventos.append((celda, True))
        if celda == meta:
            return True
        for v in vecinos_abiertos(mapa, *celda, ORDEN_DFS):
            if v not in vistos:
                if buscar(v):
                    return True
        camino.pop()
        if camino:
            eventos.append((camino[-1], False))
        return False

    resuelto = buscar((0, 0))
    if not resuelto:
        raise ValueError('Meta inaccesible')
    return dict(pisadas=len(vistos), longitud=len(camino)-1, camino=camino, eventos=eventos)


def comparar():
    """Sin argumentos, devuelve la matriz y los resultados en orden de proyección."""
    mapa = generar_laberinto(12229)
    return mapa, [dfs(mapa), resolver_mano(mapa), resolver_bfs(mapa, contar='pop'),
                  resolver_astar(mapa)]


def sudoku():
    """Sin argumentos, devuelve solución, intentos y cambios. El cero registra un borrado."""
    tabla = [int(c) for fila in PUZZLE for c in fila]
    libres = [i for i, n in enumerate(tabla) if not n]
    cambios = []
    intentos = 0

    def llenar(k):
        """Prueba la vacante k en orden de lectura y devuelve si hay solución desde ella."""
        nonlocal intentos
        if k == len(libres):
            return True
        i = libres[k]
        f, c = divmod(i, 9)
        b = 27*(f//3)+3*(c//3)
        ocupados = tabla[f*9:f*9+9]+tabla[c::9]+[tabla[b+9*j+l] for j in range(3) for l in range(3)]
        for n in range(1, 10):
            intentos += 1
            if n in ocupados:
                continue
            tabla[i] = n
            cambios.append((i, n))
            if llenar(k+1):
                return True
            tabla[i] = 0
            cambios.append((i, 0))
        return False

    if not llenar(0):
        raise ValueError('Sin solución')
    return tabla, intentos, cambios


if __name__ == '__main__':
    for r in comparar()[1]:
        print(r['pisadas'], r['longitud'], len(r.get('eventos', [])))
    inicio = perf_counter()
    sol, n, cambios = sudoku()
    print(perf_counter()-inicio, n, sum(v == 0 for _, v in cambios), sol)
