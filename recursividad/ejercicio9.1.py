def contar():
    contador = 0

    while True:
        n = input("Introduce una letra: ")
    
        if n == 'A' or n == 'a':
            contador += 1
        elif n == 'x' or n=='X':
            print("Good bye")
            break
            
        else:
            print("La letra no es valida")

    return contador

print(f"A o a Se introdujo la letra",contar(),"veces")


