# Función para generar la serie de Fibonacci hasta un número n de términos
def fibonacci(n):
    # Lista para almacenar la secuencia
    fib_sequence = []
    
    # Primeros dos números de la secuencia de Fibonacci
    a, b = 0, 1
    
    # Generar la secuencia
    for _ in range(n):
        fib_sequence.append(a)
        a, b = b, a + b  # Avanzar en la secuencia
    
    return fib_sequence

# Solicitar al usuario el número de términos
num = int(input("Introduce el número de términos de la serie de Fibonacci: "))

# Imprimir la serie de Fibonacci
print(f"Serie de Fibonacci con {num} términos:")
print(fibonacci(num))
