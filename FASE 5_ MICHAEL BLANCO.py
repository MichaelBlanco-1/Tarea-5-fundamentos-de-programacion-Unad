# Problema 4: conteo de títulos populares y actuales

# Autor: Michael Steven Blanco Castro
# Curso: Fundamentos de Programación (213022) - Grupo 213022_5
 
# Matriz: [Titulo, Año de lanzamiento, Calificación, Género]
catalogo = [
    ["Interestelar", 2014, 8.7, "Ciencia ficción"],
    ["Dune: Parte Dos", 2024, 8.5, "Ciencia ficción"],
    ["Spider-Man: No Way Home", 2021, 8.2, "Acción"],
    ["Oppenheimer", 2023, 8.9, "Drama"],
    ["Encanto", 2021, 7.2, "Animación"],
    ["Joker", 2019, 8.4, "Drama"],
    ["The Batman", 2022, 7.8, "Acción"],
    ["Top Gun: Maverick", 2022, 8.3, "Acción"]
]
 
# Criterios definidos para el ejercicio
calificacion_minima = 8.0
anio_limite = 2020
 
def contar_titulos(matriz, nota_minima, anio_minimo):
    contador = 0
 
    for titulo in matriz:
        anio = titulo[1]
        calificacion = titulo[2]
 
        if calificacion >= nota_minima and anio >= anio_minimo:
            contador += 1
 
    return contador
 
total = contar_titulos(catalogo, calificacion_minima, anio_limite)
 
print("Total de títulos que cumplen los criterios:", total)
