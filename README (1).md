# Fase 5 – Evaluación Final POA: Videoteca digital

**Curso:** Fundamentos de Programación (213022) – UNAD
**Estudiante:** James Jesus Sanchez Castillo
**Grupo:** 213022_646
**Tutora:** Flor Hernández Pérez

## Problema 4: Videoteca digital

Una videoteca digital almacena su catálogo en una matriz con el formato:

`[Título, Año de lanzamiento, Calificación (1 a 10), Género]`

El programa cuenta cuántos títulos cumplen **simultáneamente**:

- Calificación mayor o igual a un umbral definido (`UMBRAL_CALIFICACION = 8`)
- Año de lanzamiento mayor o igual a un año límite (`ANIO_LIMITE = 2015`)

## Estructuras utilizadas

- **Matriz:** lista de listas con 8 títulos.
- **Ciclo `for`:** recorre todas las filas de la matriz.
- **Condicional `if` con `and`:** evalúa los dos criterios a la vez.
- **Función `contar_titulos(matriz, umbral_calificacion, anio_limite)`:** retorna el total de títulos que cumplen.

## Cómo ejecutarlo

Requiere Python 3.

```
python videoteca.py
```

## Resultado esperado

```
Total de títulos que cumplen ambos criterios: 4
```
