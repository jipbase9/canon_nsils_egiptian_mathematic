# -*- coding: utf-8 -*-
"""Tests unitarios para `base9.egipto` usando aritmetica exacta `Fraction`."""

from fractions import Fraction
import pytest

from base9.egipto import (
    PI9,
    a_base9_str,
    berlin_dos_cuadrados,
    descomposicion_dos_novenos,
    kahun_triangulo,
    moscu_10_cesta,
    moscu_14_tronco_piramide,
    reisner_division_por_10,
    rhind_31_34_aha,
    rhind_40_progresion_aritmetica,
    rhind_41_granero,
    rhind_48_comparacion,
    rhind_50_cuadratura,
    rhind_79_progresion_geometrica,
)


def test_conversion_base9():
    assert a_base9_str(0) == "0"
    assert a_base9_str(9) == "10"
    assert a_base9_str(64) == "71"
    assert a_base9_str(640) == "781"
    assert a_base9_str(39) == "43"
    assert a_base9_str(10) == "11"


def test_rhind_50_cuadratura():
    res = rhind_50_cuadratura(Fraction(9))
    assert res["lado"] == Fraction(8)
    assert res["area_cuadrado"] == Fraction(64)
    assert res["area_circulo"] == Fraction(64)
    assert res["area_base9"] == "71"
    assert res["pi9"] == Fraction(256, 81) == PI9
    assert res["exacta"] is True


def test_rhind_41_granero():
    res = rhind_41_granero(Fraction(9), Fraction(10))
    assert res["base"] == Fraction(64)
    assert res["volumen"] == Fraction(640)
    assert res["base_base9"] == "71"
    assert res["volumen_base9"] == "781"


def test_rhind_48_comparacion():
    res = rhind_48_comparacion(Fraction(9), Fraction(9))
    assert res["area_circulo"] == Fraction(64)
    assert res["area_cuadrado"] == Fraction(81)
    assert res["relacion"] == Fraction(64, 81)
    assert res["relacion"] == res["esperada"]


def test_rhind_31_34_aha():
    res = rhind_31_34_aha(Fraction(33))
    assert res["factor"] == Fraction(97, 42)
    assert res["x"] == Fraction(1386, 97)
    assert res["verificacion"] is True


def test_rhind_40_progresion_aritmetica():
    res = rhind_40_progresion_aritmetica(Fraction(100), 5)
    assert res["a"] == Fraction(5, 3)
    assert res["d"] == Fraction(55, 6)
    assert res["partes"] == [
        Fraction(5, 3),
        Fraction(65, 6),
        Fraction(20),
        Fraction(175, 6),
        Fraction(115, 3),
    ]
    assert res["suma_total"] == Fraction(100)
    assert res["razon_cumplida"] is True


def test_rhind_79_progresion_geometrica():
    res = rhind_79_progresion_geometrica(7, 5)
    assert res["terminos"] == [
        Fraction(1),
        Fraction(7),
        Fraction(49),
        Fraction(343),
        Fraction(2401),
    ]
    assert res["suma"] == Fraction(2801)


def test_moscu_14_y_10():
    tronco = moscu_14_tronco_piramide(Fraction(4), Fraction(2), Fraction(6))
    assert tronco["volumen"] == Fraction(56)

    cesta = moscu_10_cesta(Fraction(9, 2))
    assert cesta["factor_area"] == Fraction(128, 81)
    assert cesta["area"] == Fraction(32)


def test_berlin_dos_cuadrados():
    res = berlin_dos_cuadrados(Fraction(100), Fraction(3, 4))
    assert res["x"] == Fraction(6)
    assert res["y"] == Fraction(8)
    assert res["suma_areas"] == Fraction(100)


def test_kahun_turin_y_reisner():
    tri = kahun_triangulo(Fraction(9), Fraction(9))
    assert tri["area"] == Fraction(81, 2)

    dos_nov = descomposicion_dos_novenos()
    assert dos_nov["suma"] == dos_nov["objetivo"] == Fraction(2, 9)

    reis = reisner_division_por_10(Fraction(39), Fraction(10))
    assert reis["cociente"] == Fraction(39, 10)
    assert reis["suma_egipcia"] == Fraction(39, 10)
    assert reis["trabajo_base9"] == "43"
    assert reis["cuadrilla_base9"] == "11"


def test_rhind_40_hombres_invalido():
    with pytest.raises(ValueError):
        rhind_40_progresion_aritmetica(Fraction(100), 4)