"""
Funciones utilitarias del proyecto.
NOTA: Algunas funciones tienen problemas de rendimiento o edge cases.
"""

import re
from collections import Counter


def limpiar_texto(texto):
    """Elimina caracteres especiales y espacios extra de un texto."""
    texto = re.sub(r"[^\w\s]", "", texto)
    texto = re.sub(r"\s+", " ", texto)
    return texto.strip()


def contar_palabras(texto):
    """Cuenta la frecuencia de cada palabra en un texto."""
    palabras = limpiar_texto(texto).lower().split()
    return dict(Counter(palabras))


def validar_email(email):
    """Valida si un string es un email valido."""
    patron = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"
    return bool(re.match(patron, email))


def celsius_a_fahrenheit(celsius):
    """Convierte Celsius a Fahrenheit."""
    return celsius * 9 / 5 + 32


def fahrenheit_a_celsius(fahrenheit):
    """Convierte Fahrenheit a Celsius."""
    return (fahrenheit - 32) * 5 / 9


def aplanar_lista(lista_anidada):
    """Aplana una lista anidada a un solo nivel."""
    resultado = []
    for item in lista_anidada:
        if isinstance(item, list):
            resultado.extend(aplanar_lista(item))
        else:
            resultado.append(item)
    return resultado


def invertir_diccionario(diccionario):
    """Invierte las claves y valores de un diccionario."""
    return {v: k for k, v in diccionario.items()}


def buscar_patron(texto, patron):
    """Busca todas las coincidencias de un patron regex en un texto."""
    return re.findall(patron, texto)


def ordenar_lista(lista, clave=None, reverso=False):
    """Ordena una lista de elementos o de diccionarios.

    Args:
        lista: Lista a ordenar.
        clave: Clave a usar cuando los elementos son diccionarios.
        reverso: Si es True, ordena de mayor a menor.

    Returns:
        Nueva lista ordenada (no modifica la original).
    """
    if not lista:
        return []
    if clave is not None:
        return sorted(lista, key=lambda x: x[clave], reverse=reverso)
    return sorted(lista, reverse=reverso)


def generar_slug(texto):
    """Genera un slug URL-friendly a partir de un texto."""
    texto = texto.lower().strip()
    texto = re.sub(r"[^\w\s-]", "", texto)
    texto = re.sub(r"[\s_]+", "-", texto)
    texto = re.sub(r"-+", "-", texto)
    return texto
