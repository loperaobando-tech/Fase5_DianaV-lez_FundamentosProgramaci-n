# ---------------------------------------------------------
# EXAMEN FINAL - FUNDAMENTOS DE PROGRAMACION
# Problema 4 - Videoteca Digital
#
# Estudiante: Diana Cristina Vélez Lopera
# Grupo: 213022_525
# Curso: Fundamentos de Programacion
#
# Descripcion:
# Programa en Python que permite identificar
# titulos audiovisuales que cumplen criterios
# de calificacion y año de lanzamiento.
# ---------------------------------------------------------

# MATRIZ DE TITULOS AUDIOVISUALES
# Columna 0: Titulo
# Columna 1: Año de Lanzamiento
# Columna 2: Calificacion
# Columna 3: Genero

TITULOS = [
    ["Avatar", 2009, 10, "Ciencia Ficcion"],
    ["El Secreto de Sus Ojos", 2009, 9, "Drama"],
    ["Titanic", 1997, 10, "Romance"],
    ["Mario Bros", 2023, 7, "Animacion"],
    ["Dune", 2021, 9, "Ciencia Ficcion"],
    ["Interestelar", 2014, 10, "Ciencia Ficcion"],
    ["Son Como Niños", 2010, 8, "Comedia"]
]

# ---------------------------------------------------------
# FUNCION PARA CONTAR TITULOS QUE CUMPLEN LOS CRITERIOS
# ---------------------------------------------------------

def contar_titulos(matriz, calificacion_minima, anio_minimo):

    contador = 0

    print("Titulos que cumplen los criterios:\n")

    for titulo in matriz:

        nombre = titulo[0]
        anio = titulo[1]
        calificacion = titulo[2]

        # VALIDACION DE LOS CRITERIOS

        if calificacion >= calificacion_minima and anio >= anio_minimo:

            print(nombre, "-", anio, "- Calificacion:", calificacion)

            contador += 1

    return contador

# ---------------------------------------------------------
# VARIABLES DE BUSQUEDA
# ---------------------------------------------------------

calificacion_minima = 9
anio_minimo = 2000

# ---------------------------------------------------------
# LLAMADO DE LA FUNCION
# ---------------------------------------------------------

resultado = contar_titulos(
    TITULOS,
    calificacion_minima,
    anio_minimo
)

# ---------------------------------------------------------
# RESULTADO FINAL
# ---------------------------------------------------------

print("\nCantidad de títulos que cumplen los criterios:", resultado)



