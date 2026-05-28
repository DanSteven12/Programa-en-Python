
limite_superior = int(input("Introduce un número límite: "))

numeros = list(range(0, limite_superior + 1))

print("La secuencia de números es:", " + ".join(map(str, numeros)))

sumtotal = sum(numeros)

print(f"La suma total es: {sumtotal}")
