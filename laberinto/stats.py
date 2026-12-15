# -*- coding: utf-8 -*-
"""Estadistica en muchos laberintos (Python puro + procesos).

Genera N laberintos con el generador canonico (Python, ``random``) y
resuelve cada uno con los cuatro algoritmos de ``laberinto.core``
(``_resolver_todo``), con las convenciones canonicas. La generacion y
la resolucion se reparten entre procesos porque son la parte lenta en
Python puro.

Una victoria en pisadas es ser el unico con el minimo numero de
casillas pisadas; los empates se cuentan aparte (``empates``). La mano
que no llega (isla interior) pierde siempre.
"""

import json
import os
from concurrent.futures import ProcessPoolExecutor

import numpy as np

from laberinto.core import (BUCLES, COLUMNAS, FILAS, ORDEN_DFS,
                            generar_laberinto, resolver_astar, resolver_bfs,
                            resolver_dfs, resolver_mano)


def _resolver_todo(abierto, filas, columnas, meta=-1):
    """Resuelve un laberinto con los cuatro algoritmos (Python puro).

    Llama a los resolvedores de ``laberinto.core`` con las
    convenciones canonicas: mano derecha; DFS con orden ORDEN_DFS
    contando celdas al descubrirlas; BFS contando celdas al
    extraerlas; A* (f, h, insercion) con closed set. La mano que no
    llega (isla interior) devuelve -1, -1: su resolvedor devuelve
    pisadas None y aqui se traduce al centinela.

    Parametros:
        abierto: mascara 2-D (filas, columnas) de direcciones abiertas.
        filas, columnas: tamano de la rejilla.
        meta: indice lineal de la celda de salida (-1 = esquina
            opuesta, el defecto; se usa en los tests de la isla).

    Devuelve:
        Vector int64 de 8: [mano_p, mano_l, dfs_p, dfs_l, bfs_p,
        bfs_l, astar_p, astar_l] (pisadas y longitud de camino).
    """
    if meta < 0:
        meta_celda = (filas - 1, columnas - 1)
    else:
        meta_celda = (meta // columnas, meta % columnas)
    mano = resolver_mano(abierto, meta=meta_celda)
    dfs = resolver_dfs(abierto, meta=meta_celda, orden=ORDEN_DFS,
                       contar="push")
    bfs = resolver_bfs(abierto, meta=meta_celda, contar="pop")
    astar = resolver_astar(abierto, meta=meta_celda)
    if mano["pisadas"] is None:
        mano_p, mano_l = -1, -1
    else:
        mano_p, mano_l = mano["pisadas"], mano["longitud"]
    return np.array([mano_p, mano_l,
                     dfs["pisadas"], dfs["longitud"],
                     bfs["pisadas"], bfs["longitud"],
                     astar["pisadas"], astar["longitud"]],
                    dtype=np.int64)


def _un_laberinto(semilla, filas=FILAS, columnas=COLUMNAS, bucles=BUCLES):
    """Genera un laberinto y lo resuelve (tarea de worker).

    Parametros:
        semilla, filas, columnas, bucles: como en generar_laberinto.

    Devuelve:
        Vector de 8 enteros con pisadas y longitud por algoritmo.
    """
    abierto = generar_laberinto(int(semilla), filas=filas,
                                columnas=columnas, bucles=bucles)
    return _resolver_todo(abierto, filas, columnas)


def _lote(semillas, filas=FILAS, columnas=COLUMNAS, bucles=BUCLES):
    """Resuelve un lote de semillas (se usa en serie o en un worker).

    Parametros:
        semillas: iterable de enteros.
        filas, columnas, bucles: como en generar_laberinto.

    Devuelve:
        Matriz (len(semillas), 8) con los resultados.
    """
    return np.array([_un_laberinto(s, filas, columnas, bucles)
                     for s in semillas], dtype=np.int64)


def _media_sin_fallos(columna):
    """Media de una columna excluyendo los fallos (valores -1).

    La mano que no llega (isla interior) devuelve pisadas y camino -1:
    ese centinela no es un dato y no debe entrar en la media. Si todos
    los valores son fallos, la media no existe y devuelve None.

    Parametros:
        columna: vector 1-D de enteros con los valores por laberinto.

    Devuelve:
        Media redondeada a 2 decimales, o None si no hay valores
        validos.
    """
    validos = columna[columna >= 0]
    if len(validos) == 0:
        return None
    return round(float(validos.mean()), 2)


def resumir(resultados):
    """Resume una matriz de resultados en porcentajes y medias.

    Parametros:
        resultados: matriz (N, 8) con [mano_p, mano_l, dfs_p, dfs_l,
            bfs_p, bfs_l, astar_p, astar_l] por fila.

    Devuelve:
        Diccionario con victorias y empates en pisadas, medias de
        pisadas y de camino (excluyendo los fallos de la mano, -1),
        fracasos de la mano y camino mas corto medio (BFS).
    """
    n = len(resultados)
    nombres = ("mano", "dfs", "bfs", "astar")
    pisadas = np.stack([resultados[:, 0], resultados[:, 2],
                        resultados[:, 4], resultados[:, 6]], axis=1)
    pisadas = np.where(pisadas < 0, 10 ** 9, pisadas)  # La mano que no llega pierde.
    minimo = pisadas.min(axis=1)
    ganadores = pisadas == minimo[:, None]
    n_ganadores = ganadores.sum(axis=1)
    victorias = {nombre: int(ganadores[:, i].sum())
                 for i, nombre in enumerate(nombres)}
    victorias_unicas = {nombre: int(((ganadores[:, i]) & (n_ganadores == 1)).sum())
                        for i, nombre in enumerate(nombres)}
    return {
        "n": int(n),
        "victorias": victorias,
        "victorias_unicas": victorias_unicas,
        "porcentaje_victoria_unica": {
            nombre: round(100.0 * victorias_unicas[nombre] / n, 2)
            for nombre in nombres},
        "empates": int((n_ganadores > 1).sum()),
        "mano_falla": int((resultados[:, 0] < 0).sum()),
        "media_pisadas": {nombre: _media_sin_fallos(resultados[:, j])
                          for nombre, j in zip(nombres, (0, 2, 4, 6))},
        "media_camino": {nombre: _media_sin_fallos(resultados[:, j])
                         for nombre, j in zip(nombres, (1, 3, 5, 7))},
        "camino_mas_corto_medio": round(float(resultados[:, 5].mean()), 2),
    }


def corrida(n=20000, semilla_base=0, filas=FILAS, columnas=COLUMNAS,
            bucles=BUCLES, procesos=None, guardar=None):
    """Corre la estadistica en N laberintos y la resume.

    Parametros:
        n: numero de laberintos (semillas semilla_base .. +n-1).
        semilla_base: primera semilla del lote.
        filas, columnas, bucles: como en generar_laberinto.
        procesos: numero de procesos (por defecto, nucleos de la maquina).
        guardar: ruta base (sin extension) donde escribir el resumen
            JSON y el CSV con los N resultados; None no guarda nada.

    Devuelve:
        Tupla (resumen, resultados) con el diccionario de resumir() y
        la matriz (N, 8).
    """
    semillas = list(range(semilla_base, semilla_base + n))
    procesos = procesos or os.cpu_count() or 1
    if procesos <= 1 or n < 2 * procesos:
        resultados = _lote(semillas, filas, columnas, bucles)
    else:
        lotes = np.array_split(np.array(semillas), procesos)
        with ProcessPoolExecutor(max_workers=procesos) as pool:
            partes = list(pool.map(_lote, [list(l) for l in lotes],
                                   [filas] * procesos, [columnas] * procesos,
                                   [bucles] * procesos))
        resultados = np.concatenate(partes, axis=0)
    resumen = resumir(resultados)
    resumen.update({"semilla_base": semilla_base, "filas": filas,
                    "columnas": columnas, "bucles": bucles})
    if guardar:
        with open(guardar + ".json", "w", encoding="utf-8") as f:
            json.dump(resumen, f, indent=2, ensure_ascii=False)
        np.savetxt(guardar + ".csv", resultados, fmt="%d", delimiter=",",
                   header="mano_p,mano_l,dfs_p,dfs_l,bfs_p,bfs_l,astar_p,astar_l",
                   comments="")
    return resumen, resultados
