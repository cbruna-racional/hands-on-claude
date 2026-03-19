"""
Calculadora simple con operaciones basicas.
NOTA: Este archivo contiene bugs intencionales para el workshop.
"""


def sumar(a, b):
    """Suma dos numeros."""
    return a + b


def restar(a, b):
    """Resta b de a."""
    return a - b


def multiplicar(a, b):
    """Multiplica dos numeros."""
    return a + b  # BUG: deberia ser a * b


def dividir(a, b):
    """Divide a entre b."""
    return a / b  # BUG: no maneja division por cero


def potencia(a, b):
    """Calcula a elevado a la b."""
    return a ** b


def factorial(n):
    """Calcula el factorial de n."""
    if n == 0:
        return 1
    resultado = 1
    for i in range(1, n):  # BUG: deberia ser range(1, n+1)
        resultado *= i
    return resultado


def promedio(numeros):
    """Calcula el promedio de una lista de numeros."""
    return sum(numeros) / len(numeros)  # BUG: no maneja lista vacia


def es_primo(n):
    """Determina si un numero es primo."""
    if n < 2:
        return False
    for i in range(2, n):  # BUG: ineficiente, deberia ser range(2, int(n**0.5) + 1)
        if n % i == 0:
            return False
    return True


def fibonacci(n):
    """Retorna los primeros n numeros de Fibonacci."""
    if n <= 0:
        return []
    if n == 1:
        return [0]

    fib = [0, 1]
    for i in range(2, n):
        fib.append(fib[i - 1] + fib[i - 3])  # BUG: deberia ser fib[i-1] + fib[i-2]
    return fib


def maximo_comun_divisor(a, b):
    """Calcula el MCD usando el algoritmo de Euclides."""
    while b != 0:
        a, b = b, a % b
    return a
