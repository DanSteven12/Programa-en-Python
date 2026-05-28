# n=int(input("numero de alumnos:"))
# vectorA=[]
# for i in range(0,n):
#     vectorA.append((input("ingresa los nombres de los estudiantes")))
#     print(vectorA)

#tarea crear dos array unidimensionales que tengan el mismo tamaño introducido desde teclado; en un arreglo se almacenaran 
#los nombres de las personas como cadenas y en el otro array se almacenara la longitud de los nombres introducidos

tamaño = int(input("Ingrese el tamaño de los arreglos: "))
nombres = []
longitudes = []

for i in range(tamaño):
        nombre = input(f"Ingrese el nombre: ")
        nombres.append(nombre)
        longitud = len(nombre)
        longitudes.append(longitud)

print("Nombres ingresados:")
for nombre in nombres:
        print(nombre)

print("Longitudes de los nombres: de los nombres", nombres)
for longitud in longitudes:
        print(longitud)


