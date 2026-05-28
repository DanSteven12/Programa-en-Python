nombres = []
calificaciones = []

while True:
    nombre = input("Introduce el nombre del alumno (o * para terminar): ")
    
    if nombre == "*":
        break
    
    calificacion = float(input(f"Introduce la calificación de {nombre}: "))

    nombres.append(nombre)
    calificaciones.append(calificacion)

print("\nNombres:", nombres)
print("Calificaciones:", calificaciones)


indice_max = calificaciones.index(max(calificaciones))
mejor_alumno = nombres[indice_max]
mejor_calificacion = calificaciones[indice_max]


print(f"\nEl alumno con la calificación más alta es {mejor_alumno} con {mejor_calificacion} puntos.")
