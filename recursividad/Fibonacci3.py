
# Función para obtener el enésimo término de la serie de Fibonacci
def fibonacci(n):
    if n <= 0:
        return "El número debe ser mayor que 0"
    elif n == 1:
        return 0
    elif n == 2:
        return 1
    else:
        a, b = 0, 1
        for _ in range(n - 2):
            a, b = b, a + b
        return b

# Función para imprimir la serie de Fibonacci hasta n términos
def fibonacci_sequence(n):
    for i in range(1, n + 1):
        print(fibonacci(i), end=" ")

# Solicitar al usuario un número
n = int(input("Introduce un número para calcular la serie "))

# Imprimir la serie de Fibonacci
print(f"Serie de Fibonacci con {n} términos:")
fibonacci_sequence(n)

