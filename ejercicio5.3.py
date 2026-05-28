
print("elige una opcion entre:")
print("1.suma \n2.resta \n3.multi \n4.division \n5.salir\n")
print("cual vas a elegir")
opcion = input()

if opcion == "1":
    print("estas en la suma")
    print("ingresa un numero:")
    a= int(input())
    print("ingresa un numero:")
    b = int(input())
    resultado=a+b
    print("el resultado es:",resultado)
elif opcion == "2":
    print("estas en la resta")
    print("ingresa un numero:")
    a= int(input())
    print("ingresa un numero:")
    b = int(input ())
    resultado=a-b
    print("el resultado es:",resultado)
elif opcion == "3":
    print("estas en multi")
    print("ingresa un numero:")
    a= int(input())
    print("ingresa un numero:")
    b = int(input ())
    resultado=a*b
    print("el resultado es:",resultado)
elif opcion == "4":
    print("estas en division")
    print("ingresa un numero:")
    a= int(input())
    print("ingresa un numero:")
    b = int(input ())
    resultado=a/b
    print("el resultado es:",resultado)
elif opcion == "5":
    print("bye")
else:
    print("Numero invalido")
    
#     val = input("Menu""\n1.Suma""\n2.resta""\n3.MUl""\n4.Div""\n5.Bye" "\n")
# valora = "1"
# valore = "2"
# valori = "3"
# valoro = "4"

# if val ==valora:
#     valorA = float(input("valor1:"))
#     valorB = float(input("valor2:"))
#     R = (valorA)+(valorB)
#     print("el resultado es",R)
    
# elif val == valore:
#     valora = float(input("valor1:"))
#     valorb = float(input("valor2:"))
#     p = (valora)-(valorb)
#     print("El resultado es",p)
    
# elif val == valori:
#     valorF = float(input("valor1:"))
#     valorT = float(input("valor2:"))
#     L = (valorF)*(valorT)
#     print("Esta es MUl",L)
    
# elif val == valoro:
#     valorD = float(input("valor1:"))
#     valord = float(input("valor2:"))
#     Div = (valorD)/(valord)
#     print("Esta es Div",Div)
    
    
# else:
#     print("Byee")