e = 0
m = 0
letras = 0

while letras < 8:
    letra = input("Introduce una letra: ").lower()
    
    if letra == 'e':
        e += 1
    elif letra == 'm':
        m += 1
    letras += 1

print(f"Se introdujo la letra 'E' o 'e' {e} veces.")
print(f"Se introdujo la letra 'M' o 'm' {m} veces.")
