# -*- coding: utf-8 -*-
"""
Fase 5 - Evaluación Final POA
Curso: Fundamentos de Programación (213022) - UNAD
Problema 4: Videoteca digital
Estudiante: James Jesus Sanchez Castillo - Código: 10692475

Cuenta cuántos títulos del catálogo cumplen simultáneamente:
  - Calificación >= umbral definido
  - Año de lanzamiento >= año límite establecido
"""

# ---------------- Constantes (criterios de la búsqueda) ----------------
UMBRAL_CALIFICACION = 8      # calificación mínima (escala 1 a 10)
ANIO_LIMITE = 2015           # año de lanzamiento mínimo

# Índices de las columnas de la matriz
TITULO = 0
ANIO = 1
CALIFICACION = 2
GENERO = 3

# ---------------- Datos iniciales: matriz con 8 títulos ----------------
# Formato por fila: [Título, Año de lanzamiento, Calificación (1 a 10), Género]
catalogo = [
    ["El viaje de Ana",      2018, 9, "Drama"],
    ["Noche en la ciudad",   2012, 8, "Thriller"],
    ["Robots del mañana",    2021, 7, "Ciencia ficción"],
    ["Risas en familia",     2016, 8, "Comedia"],
    ["El último guardián",   2009, 10, "Acción"],
    ["Mares profundos",      2020, 9, "Documental"],
    ["Sombras del pasado",   2015, 6, "Terror"],
    ["Código secreto",       2023, 8, "Suspenso"],
]


# ---------------- Módulo: función de conteo ----------------
def contar_titulos(matriz, umbral_calificacion, anio_limite):
    """Recorre la matriz y cuenta los títulos que cumplen ambos criterios."""
    contador = 0
    for fila in matriz:
        if fila[CALIFICACION] >= umbral_calificacion and fila[ANIO] >= anio_limite:
            contador = contador + 1
    return contador


# ---------------- Programa principal ----------------
def main():
    print("=" * 60)
    print("        VIDEOTECA DIGITAL - CATÁLOGO DE TÍTULOS")
    print("=" * 60)
    print(f"{'Título':<22}{'Año':<7}{'Calif.':<8}{'Género'}")
    print("-" * 60)
    for fila in catalogo:
        print(f"{fila[TITULO]:<22}{fila[ANIO]:<7}{fila[CALIFICACION]:<8}{fila[GENERO]}")
    print("-" * 60)

    print("Criterios aplicados:")
    print(f"  - Calificación mayor o igual a {UMBRAL_CALIFICACION}")
    print(f"  - Año de lanzamiento mayor o igual a {ANIO_LIMITE}")

    total = contar_titulos(catalogo, UMBRAL_CALIFICACION, ANIO_LIMITE)

    print("=" * 60)
    print(f"Total de títulos que cumplen ambos criterios: {total}")
    print("=" * 60)


main()
