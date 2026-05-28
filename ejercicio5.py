#programa que compare cual de los dos numeros es mayor,menor o igual

a = input("captura de un numero :")
b = input("captura otro numero:")

if a == b:
    print("los numeros son iguales!")
elif a > b:
    print(f"{a} es mayor que {b}")
else:
    print(f"{b} es mayor que {a}")