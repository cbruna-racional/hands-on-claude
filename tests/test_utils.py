"""Tests para las utilidades."""

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from src.utils import (
    limpiar_texto,
    contar_palabras,
    validar_email,
    celsius_a_fahrenheit,
    fahrenheit_a_celsius,
    aplanar_lista,
    invertir_diccionario,
    ordenar_lista,
    generar_slug,
)


def test_limpiar_texto():
    assert limpiar_texto("  Hola,  mundo!  ") == "Hola mundo"
    assert limpiar_texto("test@#$123") == "test123"


def test_contar_palabras():
    resultado = contar_palabras("hola mundo hola")
    assert resultado == {"hola": 2, "mundo": 1}


def test_validar_email():
    assert validar_email("test@example.com") is True
    assert validar_email("invalid-email") is False
    assert validar_email("user@domain") is False


def test_celsius_a_fahrenheit():
    assert celsius_a_fahrenheit(0) == 32
    assert celsius_a_fahrenheit(100) == 212


def test_fahrenheit_a_celsius():
    assert fahrenheit_a_celsius(32) == 0
    assert fahrenheit_a_celsius(212) == 100


def test_aplanar_lista():
    assert aplanar_lista([1, [2, 3], [4, [5, 6]]]) == [1, 2, 3, 4, 5, 6]
    assert aplanar_lista([]) == []


def test_invertir_diccionario():
    assert invertir_diccionario({"a": 1, "b": 2}) == {1: "a", 2: "b"}


def test_ordenar_lista():
    assert ordenar_lista([3, 1, 2]) == [1, 2, 3]
    assert ordenar_lista([3, 1, 2], reverso=True) == [3, 2, 1]
    assert ordenar_lista([]) == []


def test_ordenar_lista_por_clave():
    items = [{"nombre": "Carlos", "edad": 30}, {"nombre": "Ana", "edad": 25}]
    assert ordenar_lista(items, clave="edad") == [
        {"nombre": "Ana", "edad": 25},
        {"nombre": "Carlos", "edad": 30},
    ]
    assert ordenar_lista(items, clave="nombre", reverso=True) == [
        {"nombre": "Carlos", "edad": 30},
        {"nombre": "Ana", "edad": 25},
    ]


def test_ordenar_lista_no_modifica_original():
    original = [3, 1, 2]
    ordenar_lista(original)
    assert original == [3, 1, 2]


def test_generar_slug():
    assert generar_slug("Hola Mundo!") == "hola-mundo"
    assert generar_slug("  Multiple   Spaces  ") == "multiple-spaces"
