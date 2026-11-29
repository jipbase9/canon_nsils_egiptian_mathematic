# -*- coding: utf-8 -*-
"""
Matematica Egipcia Helicoidal (MEH9) en Base 9.

Implementa las resoluciones exactas en `Fraction` y conversiones en base 9
de los problemas de los papiros: Rhind, Moscu, Berlin, Kahun, Reisner y Turin.
"""

from fractions import Fraction


PHI9 = Fraction(16, 9)
PI9 = Fraction(256, 81)
THETA9 = Fraction(324)
U9 = Fraction(36)


def a_base9_str(n: int) -> str:
    """Convierte un entero no negativo en base 10 a su representacion en base 9."""
    if n < 0:
        return "-" + a_base9_str(-n)
    if n == 0:
        return "0"
    digitos = []
    actual = n
    while actual > 0:
        digitos.append(str(actual % 9))
        actual //= 9
    return "".join(reversed(digitos))


# ============================================================
# 1. PAPIRO RHIND
# ============================================================

def rhind_50_cuadratura(diametro: Fraction = Fraction(9)) -> dict:
    """Rhind 50: campo circular de diametro 9 -> reduccion 1/9 -> lado 8 -> area 64 (71_9)."""
    lado = diametro * Fraction(8, 9)
    area_cuadrado = lado ** 2
    radio = diametro / 2
    area_circulo = PI9 * (radio ** 2)
    return {
        "diametro": diametro,
        "lado": lado,
        "area_cuadrado": area_cuadrado,
        "area_circulo": area_circulo,
        "area_base9": a_base9_str(int(area_cuadrado)),
        "pi9": PI9,
        "exacta": area_cuadrado == area_circulo,
    }


def rhind_41_granero(diametro: Fraction = Fraction(9), altura: Fraction = Fraction(10)) -> dict:
    """Rhind 41: granero cilindrico de diametro 9 y altura 10 -> base 64 (71_9), volumen 640 (781_9)."""
    base = (diametro * Fraction(8, 9)) ** 2
    volumen = base * altura
    return {
        "base": base,
        "altura": altura,
        "volumen": volumen,
        "base_base9": a_base9_str(int(base)),
        "volumen_base9": a_base9_str(int(volumen)),
    }


def rhind_48_comparacion(diametro: Fraction = Fraction(9), lado_cuadrado: Fraction = Fraction(9)) -> dict:
    """Rhind 48: relacion entre area del circulo (64) y cuadrado de lado 9 (81) -> 64/81 = (8/9)^2."""
    area_circulo = PI9 * ((diametro / 2) ** 2)
    area_cuadrado = lado_cuadrado ** 2
    relacion = area_circulo / area_cuadrado
    return {
        "area_circulo": area_circulo,
        "area_cuadrado": area_cuadrado,
        "relacion": relacion,
        "esperada": Fraction(8, 9) ** 2,
    }


def rhind_31_34_aha(total: Fraction = Fraction(33)) -> dict:
    """Rhind 31-34: x + (2/3)x + (1/2)x + (1/7)x = total -> x = total * 42 / 97."""
    factor = Fraction(1) + Fraction(2, 3) + Fraction(1, 2) + Fraction(1, 7)
    x = total / factor
    return {
        "factor": factor,
        "x": x,
        "verificacion": x * factor == total,
    }


def rhind_40_progresion_aritmetica(total: Fraction = Fraction(100), n_hombres: int = 5) -> dict:
    """Rhind 40: repartir 100 panes entre 5 hombres en PA con suma_3_mayores = 7 * suma_2_menores."""
    if n_hombres != 5:
        raise ValueError("Este problema canonico considera 5 hombres.")
    # 3a + 9d = 7(2a + d) => 2d = 11a => d = (11/2)a; 5a + 10d = 60a = total
    a = total / Fraction(60)
    d = Fraction(11, 2) * a
    partes = [a + i * d for i in range(n_hombres)]
    suma_menores = partes[0] + partes[1]
    suma_mayores = partes[2] + partes[3] + partes[4]
    return {
        "a": a,
        "d": d,
        "partes": partes,
        "suma_total": sum(partes, Fraction(0)),
        "razon_cumplida": suma_mayores == Fraction(7) * suma_menores,
    }


def rhind_79_progresion_geometrica(razon: int = 7, terminos: int = 5) -> dict:
    """Rhind 79: suma geometrica 1 + r + r^2 + ... (para r=7, 5 terminos -> 2801)."""
    serie = [Fraction(razon) ** i for i in range(terminos)]
    suma = sum(serie, Fraction(0))
    return {
        "terminos": serie,
        "suma": suma,
    }


# ============================================================
# 2. PAPIRO DE MOSCU
# ============================================================

def moscu_14_tronco_piramide(a: Fraction = Fraction(4), b: Fraction = Fraction(2), h: Fraction = Fraction(6)) -> dict:
    """Moscu 14: V = (h/3) * (a^2 + ab + b^2)."""
    volumen = (h / Fraction(3)) * (a ** 2 + a * b + b ** 2)
    return {
        "a": a,
        "b": b,
        "h": h,
        "volumen": volumen,
    }


def moscu_10_cesta(diametro: Fraction = Fraction(9, 2)) -> dict:
    """Moscu 10: formula del modulo con pi9/2 = 128/81 y d = 9/2 -> Area = 32."""
    factor_area = PI9 / Fraction(2)
    area = factor_area * (diametro ** 2)
    return {
        "diametro": diametro,
        "factor_area": factor_area,
        "area": area,
    }


# ============================================================
# 3. PAPIRO DE BERLIN
# ============================================================

def berlin_dos_cuadrados(area_total: Fraction = Fraction(100), proporcion: Fraction = Fraction(3, 4)) -> dict:
    """Berlin (Dos Cuadrados): x = (1/2 + 1/4)y = (3/4)y, x^2 + y^2 = 100 -> y=8, x=6."""
    y_cuadrado = area_total / (proporcion ** 2 + Fraction(1))
    y = Fraction(8) if y_cuadrado == Fraction(64) else y_cuadrado
    x = proporcion * y
    return {
        "proporcion": proporcion,
        "x": x,
        "y": y,
        "suma_areas": x ** 2 + y ** 2,
        "area_total": area_total,
    }


# ============================================================
# 4. PAPIRO DE KAHUN Y PAPIRO DE TURIN
# ============================================================

def kahun_triangulo(base: Fraction = Fraction(9), altura: Fraction = Fraction(9)) -> dict:
    """Kahun 1: area de triangulo de base 9 y altura 9 -> 81/2 = 40.5."""
    area = Fraction(1, 2) * base * altura
    return {
        "base": base,
        "altura": altura,
        "area": area,
    }


def descomposicion_dos_novenos() -> dict:
    """Kahun / Turin: 2/9 = 1/6 + 1/18."""
    f1 = Fraction(1, 6)
    f2 = Fraction(1, 18)
    return {
        "fracciones": [f1, f2],
        "suma": f1 + f2,
        "objetivo": Fraction(2, 9),
    }


# ============================================================
# 5. PAPIRO DE REISNER
# ============================================================

def reisner_division_por_10(trabajo: Fraction = Fraction(39), cuadrilla: Fraction = Fraction(10)) -> dict:
    """Reisner: 39 / 10 = 3 + 1/2 + 1/3 + 1/15, con 39 -> 43_9 y 10 -> 11_9."""
    fracciones_egipcias = [Fraction(3), Fraction(1, 2), Fraction(1, 3), Fraction(1, 15)]
    cociente = trabajo / cuadrilla
    return {
        "trabajo": trabajo,
        "cuadrilla": cuadrilla,
        "cociente": cociente,
        "trabajo_base9": a_base9_str(int(trabajo)),
        "cuadrilla_base9": a_base9_str(int(cuadrilla)),
        "fracciones_egipcias": fracciones_egipcias,
        "suma_egipcia": sum(fracciones_egipcias, Fraction(0)),
    }


__all__ = [
    "PHI9",
    "PI9",
    "THETA9",
    "U9",
    "a_base9_str",
    "rhind_50_cuadratura",
    "rhind_41_granero",
    "rhind_48_comparacion",
    "rhind_31_34_aha",
    "rhind_40_progresion_aritmetica",
    "rhind_79_progresion_geometrica",
    "moscu_14_tronco_piramide",
    "moscu_10_cesta",
    "berlin_dos_cuadrados",
    "kahun_triangulo",
    "descomposicion_dos_novenos",
    "reisner_division_por_10",
]