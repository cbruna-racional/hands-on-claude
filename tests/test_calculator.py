"""Tests para la calculadora — algunos fallan por bugs intencionales."""

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from src.calculator import (
    sumar,
    restar,
    multiplicar,
    dividir,
    potencia,
    factorial,
    promedio,
    es_primo,
    fibonacci,
    maximo_comun_divisor,
)


# --- Tests que PASAN ---


def test_sumar():
    assert sumar(2, 3) == 5
    assert sumar(-1, 1) == 0
    assert sumar(0, 0) == 0


def test_restar():
    assert restar(5, 3) == 2
    assert restar(0, 5) == -5


def test_potencia():
    assert potencia(2, 3) == 8
    assert potencia(5, 0) == 1


def test_mcd():
    assert maximo_comun_divisor(12, 8) == 4
    assert maximo_comun_divisor(17, 13) == 1


# --- Tests que FALLAN (bugs intencionales) ---


def test_multiplicar():
    assert multiplicar(3, 4) == 12  # FALLA: retorna 7 en vez de 12
    assert multiplicar(0, 5) == 0
    assert multiplicar(-2, 3) == -6


def test_dividir_por_cero():
    try:
        dividir(10, 0)
        assert False, "Deberia lanzar una excepcion"
    except ZeroDivisionError:
        pass  # FALLA: no maneja el caso elegantemente
    except ValueError:
        pass  # Esto seria lo ideal


def test_factorial():
    assert factorial(0) == 1
    assert factorial(1) == 1  # FALLA: retorna 1 pero por el motivo equivocado
    assert factorial(5) == 120  # FALLA: retorna 24 en vez de 120


def test_promedio_lista_vacia():
    try:
        promedio([])
        assert False, "Deberia manejar lista vacia"
    except ZeroDivisionError:
        pass  # FALLA: deberia lanzar ValueError con mensaje claro
    except ValueError:
        pass


def test_fibonacci():
    assert fibonacci(1) == [0]
    assert fibonacci(2) == [0, 1]
    assert fibonacci(6) == [0, 1, 1, 2, 3, 5]  # FALLA: bug en la formula


def test_es_primo():
    assert es_primo(2) is True
    assert es_primo(17) is True
    assert es_primo(4) is False
    assert es_primo(1) is False
