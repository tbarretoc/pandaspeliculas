import pandas as pd
import matplotlib.pyplot as plt

# 1. LEER EL ARCHIVO CSV

peliculas = pd.read_csv("peliculas.csv")

# 2. EXTRAER Y TRANSFORMAR DATOS

# Crear un nuevo DataFrame
datos = peliculas[["titulo", "genero", "calificacion"]].copy()

# Crear columna clasica
datos["clásica"] = peliculas["anio"] < 1995

# Funcion para determinar la apreciacion
def apreciacion(nota):
    if nota > 8.5:
        return "Excelente"
    elif nota >= 7:
        return "Buena"
    elif nota >= 5:
        return "Regular"
    elif nota >= 3:
        return "Mala"
    else:
        return "Pésima"

# Crear columna Apreciacion
datos["Apreciación"] = datos["calificacion"].apply(apreciacion)

# Exportar el nuevo DataFrame
datos.to_csv("peliculasResultado.csv", index=False)

# 3. ANALIZAR DATOS

# Promedio de calificacion por genero
promedio = datos.groupby("genero")["calificacion"].mean()

# Cantidad de peliculas por genero
cantidad = datos.groupby("genero").size()

# GRAFICA 1: Promedio de calificacion por genero

plt.figure(figsize=(10, 6))
promedio.plot(kind="bar", color="skyblue")

plt.title("Promedio de calificación por género")
plt.xlabel("Género")
plt.ylabel("Calificación promedio")
plt.xticks(rotation=45)
plt.ylim(0, 10)
plt.tight_layout()

plt.savefig("generosCalificaciones.png")
plt.show()
plt.close()

# GRAFICA 2: Cantidad de peliculas por genero

plt.figure(figsize=(10, 6))
cantidad.plot(kind="bar", color="lightgreen")

plt.title("Cantidad de películas por género")
plt.xlabel("Género")
plt.ylabel("Cantidad de películas")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("generosCantidad.png")
plt.show()
plt.close()