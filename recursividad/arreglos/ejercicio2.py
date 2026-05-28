# arreglo1=[1,2,3]
# arreglo2=[4,5,6]
# arreglo3=[arreglo1+arreglo2]
# print(arreglo3)

# n=int(input("ingrese el tamanio del vector:"))
# vectorA=[]
# for i in range(0,n):
#     vectorA.append(int(input("ingrese un numero:")))
#     print(vectorA)


def ordenacion_burbuja(lista):
    n = len(lista)  # Longitud de la lista
    
    # Recorremos la lista tantas veces como elementos tiene
    for i in range(n):
        # Recorremos la lista hasta el penúltimo elemento
        for j in range(0, n - 1):
            # Si el elemento actual es mayor que el siguiente, los intercambiamos
            if lista[j] > lista[j + 1]:
                lista[j], lista[j + 1] = lista[j + 1], lista[j]  # Intercambio

    return lista

# Ejemplo de uso:
mi_lista = [5, 3, 8, 1, 2]
lista_ordenada = ordenacion_burbuja(mi_lista)
print("Lista ordenada:", lista_ordenada)
