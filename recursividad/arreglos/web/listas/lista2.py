#METODO DE INSERTAR

# I = [1,2]
# I.append(3)
# print(I) #[1, 2, 3]

#   PROGRAMA DONDE INSERTE 10 NUMEROS A LA LISTA

# l = []

# for i in range(10):
#     x =int(input("dame un numero"))
#     l.append(x)
#     print(l)

#AGREGAR UNA SUBLISTA

# l =[1,2]
# l.extend([3,4])
# print(l) #[1,2,3,4]

l = [10,20,30]
for i in range(5):
    x =int(input("dame un numero:"))
    l.extend([x])
print(l)
