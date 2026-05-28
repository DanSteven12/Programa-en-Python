print("Solocitando el tamanio de la matriz")
filas = int(input("Numero de filas->"))
col = int(input("Numero de columnas->"))
A =[]
B =[]
C =[]

for i in range (filas):
    A.append([0] * col)
    B.append([0] * col)
    C.append([0] * col)
    
print("Llenando la Matriz")
for i in range(filas):
    for j in range(col):
        print("Introduce el valor de la matriz A para la posicion[%d][%d]:" %(i,j))
        A[i][j]= int(input())

print(A)