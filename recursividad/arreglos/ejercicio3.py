# def contar():
#     contardor = 0
# n=int(input("ingrese el tamanio del vector:"))
# vectorA=[]

# for i in range(n):
#     vectorA.append(int(input("ingrese un numero:")))
    
#     for i in range(n):
#         vectorA= input("Introduce un numero: ")
    
#         for numero in vectorA:
#             if numero == 5:
#                 contador += 1

#         print(vectorA)
#         print(f" 5 Se introdujo el mumero 5",vectorA(),"veces")
# contar()



def arr(tamaño, multiplos):
    arreglo = []

    for i in range(tamaño):
        valor = int(input(f"Ingrese el valor {i + 1}: "))
        arreglo.append(valor)

    multiplicados = [valor * multiplos for valor in arreglo]

    return multiplicados
try:
    tamaño = int(input("Ingrese el tamaño del arreglo: "))
    multiplos = int(input("Ingrese el valor del múltiplo: "))

    resultado = arr(tamaño, multiplos)

    print("Los múltiplos son:", resultado)
except ValueError:
    print("Ingrese un número válido para el tamaño y el múltiplo.")
