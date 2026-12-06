# Problema 4 – Videoteca Digital

## ¿Qué hace el programa?

Este programa desarrollado en Python permite identificar y contar cuántos títulos de una videoteca digital cumplen con ciertos criterios de popularidad y actualidad.

Para realizar esta tarea se utiliza una matriz que contiene el título de cada película, su año de lanzamiento, su calificación y su género.

El programa verifica dos condiciones:

- Que la calificación sea igual o superior a 8.0.
- Que el año de lanzamiento sea igual o posterior a 2020.

Solamente se cuentan las películas que cumplen ambas condiciones.

## Cómo lo ejecuto

Para ejecutar el programa se deben seguir estos pasos:

1. Tener Python instalado en el computador.
2. Descargar el archivo `problema_4_videoteca.py` desde este repositorio.
3. Abrir una terminal en la carpeta donde se encuentra el archivo.
4. Ejecutar el siguiente comando:

```bash
python problema_4_videoteca.py
```

5. El programa realizará el recorrido de la matriz y mostrará el resultado en la consola.

## Cómo está organizado el código

El código está organizado de la siguiente manera:

1. **Matriz de datos:** contiene ocho películas con su título, año de lanzamiento, calificación y género.
2. **Criterios de búsqueda:** establece una calificación mínima de 8.0 y un año límite de 2020.
3. **Función contar_titulos():** recorre la matriz y verifica si cada película cumple las dos condiciones.
4. **Contador:** aumenta en uno cada vez que encuentra una película que cumple los requisitos.
5. **Resultado:** muestra el total de películas que cumplen los criterios establecidos.

## Lo que debería mostrar

Al ejecutar el programa, el resultado esperado en la consola es:

```text
Total de títulos que cumplen los criterios: 4
```

Esto significa que, de los ocho títulos registrados en la matriz, cuatro cumplen simultáneamente con la calificación mínima y el año de lanzamiento establecido.

---

**Curso:** Fundamentos de Programación

**Institución:** Universidad Nacional Abierta y a Distancia (UNAD)

**Actividad:** Fase 5 – Evaluación Final POA

**Ejercicio:** Problema 4 – Videoteca Digital
