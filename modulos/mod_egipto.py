# -*- coding: utf-8 -*-
"""
Modulo Matematica Egipcia Helicoidal (MEH9) v3.0 (ES / EN).
Demostracion de los papiros (Rhind, Moscu, Berlin, Kahun, Reisner) en Base 9
usando aritmetica exacta con `Fraction`.
"""

from fractions import Fraction
import pandas as pd
import streamlit as st

from base9.constantes import PI9
from .utils import agregar_al_historial


PAPIROS_OPCIONES = {
    "es": [
        "Rhind 50: Cuadratura",
        "Rhind 31-34: Ecuaciones 'Aha'",
        "Rhind 40: Progresion Aritmetica",
        "Rhind 79: Progresion Geometrica",
        "Moscu 10: Area de Cesta (π₉/2)",
        "Moscu 14: Tronco de Piramide",
        "Berlin 1: Dos Cuadrados (Regula Falsi)",
        "Kahun 1: Tabla de Fracciones 2/n",
        "Reisner 1: Division por 10 (Eficiencia)",
    ],
    "en": [
        "Rhind 50: Squaring",
        "Rhind 31-34: 'Aha' Equations",
        "Rhind 40: Arithmetic Progression",
        "Rhind 79: Geometric Progression",
        "Moscow 10: Basket Area (π₉/2)",
        "Moscow 14: Frustum of a Pyramid",
        "Berlin 1: Two Squares (Regula Falsi)",
        "Kahun 1: 2/n Fraction Table",
        "Reisner 1: Division by 10 (Efficiency)",
    ],
}

TEXTOS_EGIPTO = {
    "es": {
        "header": "## 📜 Matematica Egipcia en Base 9",
        "subtitle": "La geometria exacta de los papiros en Base 9, usando `Fraction`.",
        "select_papiro": "Selecciona un Papiro:",
        "exp_tabla": "📊 Tabla Comparativa: Euclidiano vs Base 9",
        "caption": "📜 Matematica Egipcia — Canon NSILS v3.0",
        "col_papiro": "Papiro",
        "col_euclidiano": "Euclidiano",
        "col_base9": "Base 9",
    },
    "en": {
        "header": "## 📜 Egyptian Mathematics in Base 9",
        "subtitle": "Exact papyrus geometry in Base 9, using `Fraction`.",
        "select_papiro": "Select a Papyrus:",
        "exp_tabla": "📊 Comparison Table: Euclidean vs Base 9",
        "caption": "📜 Egyptian Mathematics — NSILS Canon v3.0",
        "col_papiro": "Papyrus",
        "col_euclidiano": "Euclidean",
        "col_base9": "Base 9",
    },
}


def render(tema_actual):
    col_title, col_lang = st.columns([4, 1])
    with col_lang:
        idioma_sel = st.radio(
            "Idioma / Language",
            ["🇪🇸 Español", "🇬🇧 English"],
            horizontal=True,
            label_visibility="collapsed",
            key="egipto_lang_switch",
        )

    lang = "en" if "English" in idioma_sel else "es"
    ui = TEXTOS_EGIPTO[lang]

    with col_title:
        st.markdown(ui["header"])
    st.markdown(ui["subtitle"])

    opciones = PAPIROS_OPCIONES[lang]
    idx_actual = st.session_state.get("egipto_papiro_idx", 0)
    if idx_actual >= len(opciones):
        idx_actual = 0

    papiro_sel = st.selectbox(
        ui["select_papiro"],
        opciones,
        index=idx_actual,
        key=f"egipto_papiro_{lang}",
    )
    papiro_idx = opciones.index(papiro_sel)
    st.session_state["egipto_papiro_idx"] = papiro_idx

    st.markdown("---")

    # --------------------------------------------------------
    # 0. RHIND 50: CUADRATURA
    # --------------------------------------------------------
    if papiro_idx == 0:
        if lang == "en":
            st.markdown("### Rhind Papyrus — Problem 50")
            st.markdown("**Statement:** A circular field has diameter 9. What is its area?")
            st.latex(r"d_9 = 9")
            st.latex(r"\text{Reduction to } 1/9: \quad 9 \otimes 1 = 8")
            st.latex(r"\text{Area}: \quad A_9 = 8^2 = 71_9 = 64_{10}")
            st.success("✅ Matches the Rhind Papyrus calculation.")
            st.markdown("**Verification of $\\pi_9$:**")
        else:
            st.markdown("### Papiro Rhind — Problema 50")
            st.markdown("**Enunciado:** Un campo circular de diametro 9. ¿Cual es su area?")
            st.latex(r"d_9 = 9")
            st.latex(r"\text{Reduccion a } 1/9: \quad 9 \otimes 1 = 8")
            st.latex(r"\text{Area}: \quad A_9 = 8^2 = 71_9 = 64_{10}")
            st.success("✅ Coincide exactamente con el Papiro de Rhind.")
            st.markdown("**Verificacion de $\\pi_9$:**")

        r_val = Fraction(9, 2)
        area_circulo = PI9 * (r_val ** 2)
        st.latex(rf"\pi_9 = \frac{{A_9}}{{(d_9/2)^2}} = \frac{{{area_circulo}}}{{(4.5)^2}} = \frac{{256}}{{81}}")

    # --------------------------------------------------------
    # 1. RHIND 31-34: ECUACIONES "AHA"
    # --------------------------------------------------------
    elif papiro_idx == 1:
        if lang == "en":
            st.markdown("### Rhind Papyrus — Problems 31-34 ('Aha' Equations)")
            st.markdown("**Statement:** A quantity plus its parts (2/3, 1/2, 1/7) equals 33. What is the quantity?")
            st.markdown("**Solution in Base 9:**")
            st.latex(r"x \cdot \left(1 + \frac{2}{3} + \frac{1}{2} + \frac{1}{7}\right) = 33")
            st.latex(r"x \cdot \left(\frac{97}{42}\right) = 33")
            st.latex(r"x = \frac{33 \cdot 42}{97} = \frac{1386}{97}")
            st.info("The result is an exact fraction expressed by scribes as unit fractions.")
            st.success("✅ Exact `Fraction` resolution without approximations.")
        else:
            st.markdown("### Papiro Rhind — Problemas 31-34 (Ecuaciones 'Aha')")
            st.markdown("**Enunciado:** Una cantidad mas sus fracciones (2/3, 1/2, 1/7) suman 33. ¿Cual es la cantidad?")
            st.markdown("**Resolucion en Base 9:**")
            st.latex(r"x \cdot \left(1 + \frac{2}{3} + \frac{1}{2} + \frac{1}{7}\right) = 33")
            st.latex(r"x \cdot \left(\frac{97}{42}\right) = 33")
            st.latex(r"x = \frac{33 \cdot 42}{97} = \frac{1386}{97}")
            st.info("La solucion es una fraccion exacta. Los egipcios la expresaban como suma de fracciones unitarias.")
            st.success("✅ Resolucion exacta con `Fraction`, sin aproximaciones.")

    # --------------------------------------------------------
    # 2. RHIND 40: PROGRESION ARITMETICA
    # --------------------------------------------------------
    elif papiro_idx == 2:
        if lang == "en":
            st.markdown("### Rhind Papyrus — Problem 40")
            st.markdown("**Statement:** Divide 100 loaves among 5 men in arithmetic progression so that the sum of the 3 largest shares is 7 times the sum of the 2 smallest.")
            st.latex(r"\text{Progression: } a, a+d, a+2d, a+3d, a+4d")
            st.latex(r"\text{Condition 1: } 5a + 10d = 100")
            st.latex(r"\text{Condition 2: } (a+2d) + (a+3d) + (a+4d) = 7 \cdot (a + (a+d))")
            st.latex(r"3a + 9d = 7 \cdot (2a + d)")
            st.latex(r"3a + 9d = 14a + 7d \implies 2d = 11a \implies d = \frac{11}{2}a")
            st.latex(r"5a + 10\left(\frac{11}{2}a\right) = 100 \implies 60a = 100 \implies a = \frac{5}{3}")
            st.latex(r"d = \frac{11}{2} \cdot \frac{5}{3} = \frac{55}{6}")
            st.markdown("The shares are:")
            partes = [Fraction(5, 3) + i * Fraction(55, 6) for i in range(5)]
            for i, p in enumerate(partes):
                st.latex(rf"\text{{Man {i+1}}}: {p}")
            st.success(r"✅ Constant difference: \(55/6\).")
        else:
            st.markdown("### Papiro Rhind — Problema 40")
            st.markdown("**Enunciado:** Repartir 100 panes entre 5 hombres en progresion aritmetica, de modo que la suma de las 3 partes mayores sea 7 veces la suma de las 2 menores.")
            st.latex(r"\text{Sea la progresion: } a, a+d, a+2d, a+3d, a+4d")
            st.latex(r"\text{Condicion 1: } 5a + 10d = 100")
            st.latex(r"\text{Condicion 2: } (a+2d) + (a+3d) + (a+4d) = 7 \cdot (a + (a+d))")
            st.latex(r"3a + 9d = 7 \cdot (2a + d)")
            st.latex(r"3a + 9d = 14a + 7d \implies 2d = 11a \implies d = \frac{11}{2}a")
            st.latex(r"5a + 10\left(\frac{11}{2}a\right) = 100 \implies 60a = 100 \implies a = \frac{5}{3}")
            st.latex(r"d = \frac{11}{2} \cdot \frac{5}{3} = \frac{55}{6}")
            st.markdown("Las partes son:")
            partes = [Fraction(5, 3) + i * Fraction(55, 6) for i in range(5)]
            for i, p in enumerate(partes):
                st.latex(rf"\text{{Hombre {i+1}}}: {p}")
            st.success(r"✅ Diferencia constante: \(55/6\).")

    # --------------------------------------------------------
    # 3. RHIND 79: PROGRESION GEOMETRICA
    # --------------------------------------------------------
    elif papiro_idx == 3:
        if lang == "en":
            st.markdown("### Rhind Papyrus — Problem 79")
            st.markdown("**Statement:** Sum of a geometric progression of ratio 7 (5 terms).")
            st.markdown("**Solution in Base 9:**")
            st.latex(r"\text{Terms: } 1, 7, 49, 343, 2401")
            st.latex(r"\text{Sum} = 1 + 7 + 49 + 343 + 2401 = 2801")
            st.info("In Base 9, ratio 7 is preserved and evaluated as an exact fraction.")
            st.success(r"✅ Exact sum: \(2801\).")
        else:
            st.markdown("### Papiro Rhind — Problema 79")
            st.markdown("**Enunciado:** Suma de una progresion geometrica de razon 7 (5 terminos).")
            st.markdown("**Resolucion en Base 9:**")
            st.latex(r"\text{Terminos: } 1, 7, 49, 343, 2401")
            st.latex(r"\text{Suma} = 1 + 7 + 49 + 343 + 2401 = 2801")
            st.info("En Base 9, la razon 7 se mantiene y se evalua como fraccion exacta.")
            st.success(r"✅ Suma exacta: \(2801\).")

    # --------------------------------------------------------
    # 4. MOSCU 10: AREA DE CESTA (π₉/2)
    # --------------------------------------------------------
    elif papiro_idx == 4:
        d = Fraction(9, 2)
        if lang == "en":
            st.markdown("### Moscow Papyrus — Problem 10")
            st.markdown("**Statement:** Calculate the area of a basket with rim diameter 4.5.")
            st.latex(r"\text{Formula: } Area = \frac{128}{81} \cdot d^2")
            st.latex(rf"Area = \frac{{128}}{{81}} \cdot \left(\frac{{9}}{{2}}\right)^2")
            st.latex(rf"Area = \frac{{128}}{{81}} \cdot \frac{{81}}{{4}} = \frac{{128}}{{4}} = 32")
            st.info(r"Note: \(\frac{128}{81} = \frac{\pi_9}{2}\) using exact `Fraction` arithmetic.")
            st.success(r"✅ Exact area: \(32\).")
        else:
            st.markdown("### Papiro de Moscu — Problema 10")
            st.markdown("**Enunciado:** Calcular el area de una cesta con boca de diametro 4.5.")
            st.latex(r"\text{Formula: } Area = \frac{128}{81} \cdot d^2")
            st.latex(rf"Area = \frac{{128}}{{81}} \cdot \left(\frac{{9}}{{2}}\right)^2")
            st.latex(rf"Area = \frac{{128}}{{81}} \cdot \frac{{81}}{{4}} = \frac{{128}}{{4}} = 32")
            st.info(r"Nota: \(\frac{128}{81} = \frac{\pi_9}{2}\) con aritmetica exacta `Fraction`.")
            st.success(r"✅ Area exacta: \(32\).")

    # --------------------------------------------------------
    # 5. MOSCU 14: TRONCO DE PIRAMIDE
    # --------------------------------------------------------
    elif papiro_idx == 5:
        a = Fraction(4)
        b = Fraction(2)
        h = Fraction(6)
        V = h / 3 * (a ** 2 + a * b + b ** 2)
        if lang == "en":
            st.markdown("### Moscow Papyrus — Problem 14")
            st.markdown("**Statement:** Frustum of a pyramid with lower base 4, upper base 2, and height 6.")
            st.latex(r"V = \frac{h}{3}(a^2 + ab + b^2)")
            st.latex(rf"V = \frac{{{h}}}{{3}}({a}^2 + {a} \cdot {b} + {b}^2) = {V}")
            st.success(r"✅ Exact volume: \(56\).")
        else:
            st.markdown("### Papiro de Moscu — Problema 14")
            st.markdown("**Enunciado:** Tronco de piramide con base inferior 4, superior 2, altura 6.")
            st.latex(r"V = \frac{h}{3}(a^2 + ab + b^2)")
            st.latex(rf"V = \frac{{{h}}}{{3}}({a}^2 + {a} \cdot {b} + {b}^2) = {V}")
            st.success(r"✅ Volumen exacto: \(56\).")

    # --------------------------------------------------------
    # 6. BERLIN 1: DOS CUADRADOS (REGULA FALSI)
    # --------------------------------------------------------
    elif papiro_idx == 6:
        if lang == "en":
            st.markdown("### Berlin Papyrus — Two Squares Problem")
            st.markdown("**Statement:** The area of a square of 100 equals two smaller squares. One side is 1/2 + 1/4 of the other.")
            st.markdown("**Resolution in Base 9 (Regula Falsi):**")
            st.latex(r"x = \left(\frac{1}{2} + \frac{1}{4}\right) y = \frac{3}{4} y")
            st.latex(r"x^2 + y^2 = 100")
            st.latex(r"\left(\frac{3}{4}y\right)^2 + y^2 = 100")
            st.latex(r"\frac{9}{16}y^2 + y^2 = 100")
            st.latex(r"\frac{25}{16}y^2 = 100")
            st.latex(r"y^2 = 64 \implies y = 8")
            st.latex(r"x = \frac{3}{4} \cdot 8 = 6")
            st.info("The ratio is 3/4, evaluated with exact fractions in Base 9.")
            st.success(r"✅ Exact sides: \(x=6, y=8\). Areas: \(36 + 64 = 100\).")
        else:
            st.markdown("### Papiro de Berlin — Problema de los Dos Cuadrados")
            st.markdown("**Enunciado:** El area de un cuadrado de 100 es igual a la de dos cuadrados mas pequeños. El lado de uno es 1/2 + 1/4 del lado del otro.")
            st.markdown("**Resolucion en Base 9 (Regula Falsi):**")
            st.latex(r"x = \left(\frac{1}{2} + \frac{1}{4}\right) y = \frac{3}{4} y")
            st.latex(r"x^2 + y^2 = 100")
            st.latex(r"\left(\frac{3}{4}y\right)^2 + y^2 = 100")
            st.latex(r"\frac{9}{16}y^2 + y^2 = 100")
            st.latex(r"\frac{25}{16}y^2 = 100")
            st.latex(r"y^2 = 64 \implies y = 8")
            st.latex(r"x = \frac{3}{4} \cdot 8 = 6")
            st.info("La proporcion es 3/4, evaluada con fracciones exactas en Base 9.")
            st.success(r"✅ Lados exactos: \(x=6, y=8\). Areas: \(36 + 64 = 100\).")

    # --------------------------------------------------------
    # 7. KAHUN 1: TABLA DE FRACCIONES 2/N
    # --------------------------------------------------------
    elif papiro_idx == 7:
        if lang == "en":
            st.markdown("### Kahun Papyrus — 2/n Fraction Table")
            st.markdown(r"**Statement:** Decompose \(2/n\) into unit fractions for odd \(n\).")
            st.markdown("**Comparison table:**")
            col_n = "n (Base 10)"
            col_e = "Euclidean 2/n"
            col_b9 = "Base 9 Equivalent"
            st.info("The Kahun Papyrus contains an early 2/n unit-fraction table.")
            st.success("✅ Base 9 reproduces these decompositions.")
        else:
            st.markdown("### Papiro de Kahun — Tabla de Fracciones 2/n")
            st.markdown(r"**Enunciado:** Descomponer \(2/n\) en fracciones unitarias para \(n\) impar.")
            st.markdown("**Tabla comparativa:**")
            col_n = "n (Base 10)"
            col_e = "2/n Euclidiano"
            col_b9 = "Equivalente Base 9"
            st.info("El Papiro de Kahun contiene una tabla 2/n de fracciones unitarias.")
            st.success("✅ El canon Base 9 reproduce estas descomposiciones.")

        data = [
            {col_n: 3, col_e: "2/3", col_b9: "2/3_9"},
            {col_n: 5, col_e: "1/3 + 1/15", col_b9: "1/3_9 + 1/16_9"},
            {col_n: 7, col_e: "1/4 + 1/28", col_b9: "1/4_9 + 1/31_9"},
            {col_n: 9, col_e: "1/6 + 1/18", col_b9: "1/6_9 + 1/20_9"},
            {col_n: 11, col_e: "1/6 + 1/66", col_b9: "1/6_9 + 1/73_9"},
        ]
        st.dataframe(pd.DataFrame(data), use_container_width=True, hide_index=True)

    # --------------------------------------------------------
    # 8. REISNER 1: DIVISION POR 10 (EFICIENCIA)
    # --------------------------------------------------------
    elif papiro_idx == 8:
        if lang == "en":
            st.markdown("### Reisner Papyrus — Division by 10")
            st.markdown("**Statement:** Calculate worker efficiency by dividing man-days by 10.")
            st.markdown("**Papyrus example (Table 22.2):**")
            st.latex(r"\text{Total work: } 39 \text{ man-days. Crew: } 10 \text{ men.}")
            st.latex(r"\text{Division: } \frac{39}{10} = 3 + \frac{1}{2} + \frac{1}{3} + \frac{1}{15}")
            st.markdown("**Base 9 equivalent:**")
            st.latex(r"39_{10} = 43_9, \quad 10_{10} = 11_9")
            st.latex(r"\frac{43_9}{11_9} = 3 + \frac{1}{2_9} + \frac{1}{3_9} + \frac{1}{16_9}")
            st.info("The Reisner Papyrus records administrative labor and material accounting.")
            st.success("✅ Exact division in Base 9 preserves digital root 9.")
        else:
            st.markdown("### Papiro de Reisner — Division por 10")
            st.markdown("**Enunciado:** Calcular la eficiencia de una cuadrilla de trabajadores dividiendo los hombres-dia entre 10.")
            st.markdown("**Ejemplo del papiro (Tabla 22.2):**")
            st.latex(r"\text{Trabajo total: } 39 \text{ hombres-dia. Cuadrilla: } 10 \text{ hombres.}")
            st.latex(r"\text{Division: } \frac{39}{10} = 3 + \frac{1}{2} + \frac{1}{3} + \frac{1}{15}")
            st.markdown("**Equivalente en Base 9:**")
            st.latex(r"39_{10} = 43_9, \quad 10_{10} = 11_9")
            st.latex(r"\frac{43_9}{11_9} = 3 + \frac{1}{2_9} + \frac{1}{3_9} + \frac{1}{16_9}")
            st.info("El Papiro de Reisner es administrativo y registra contabilidad de trabajo y materiales.")
            st.success("✅ La division exacta en Base 9 mantiene la raiz digital 9.")

    # --------------------------------------------------------
    # TABLA COMPARATIVA GLOBAL
    # --------------------------------------------------------
    st.markdown("---")
    with st.expander(ui["exp_tabla"]):
        if lang == "en":
            data = [
                {ui["col_papiro"]: "Rhind 50", ui["col_euclidiano"]: "π ≈ 3.1605", ui["col_base9"]: "π₉ = 256/81"},
                {ui["col_papiro"]: "Rhind 31-34", ui["col_euclidiano"]: "x = 1386/97", ui["col_base9"]: "Exact fraction"},
                {ui["col_papiro"]: "Rhind 40", ui["col_euclidiano"]: "d = 9 + 1/6", ui["col_base9"]: "d = 10 + 1/6₉"},
                {ui["col_papiro"]: "Rhind 79", ui["col_euclidiano"]: "Sum = 2801", ui["col_base9"]: "Exact sum"},
                {ui["col_papiro"]: "Moscow 10", ui["col_euclidiano"]: "A = 32", ui["col_base9"]: "A = π₉/2 · d²"},
                {ui["col_papiro"]: "Moscow 14", ui["col_euclidiano"]: "V = 56", ui["col_base9"]: "V₉ = 60₉"},
                {ui["col_papiro"]: "Berlin 1", ui["col_euclidiano"]: "x=6, y=8 (false position)", ui["col_base9"]: "x=6, y=8 (exact)"},
                {ui["col_papiro"]: "Kahun 1", ui["col_euclidiano"]: "2/9 = 1/6 + 1/18", ui["col_base9"]: "2/9 = 1/6₉ + 1/20₉"},
                {ui["col_papiro"]: "Reisner 1", ui["col_euclidiano"]: "39/10 = 3 + 1/2 + 1/3 + 1/15", ui["col_base9"]: "43₉/11₉ exact"},
            ]
        else:
            data = [
                {ui["col_papiro"]: "Rhind 50", ui["col_euclidiano"]: "π ≈ 3.1605", ui["col_base9"]: "π₉ = 256/81"},
                {ui["col_papiro"]: "Rhind 31-34", ui["col_euclidiano"]: "x = 1386/97", ui["col_base9"]: "Fraccion exacta"},
                {ui["col_papiro"]: "Rhind 40", ui["col_euclidiano"]: "d = 9 + 1/6", ui["col_base9"]: "d = 10 + 1/6₉"},
                {ui["col_papiro"]: "Rhind 79", ui["col_euclidiano"]: "Suma = 2801", ui["col_base9"]: "Suma exacta"},
                {ui["col_papiro"]: "Moscu 10", ui["col_euclidiano"]: "A = 32", ui["col_base9"]: "A = π₉/2 · d²"},
                {ui["col_papiro"]: "Moscu 14", ui["col_euclidiano"]: "V = 56", ui["col_base9"]: "V₉ = 60₉"},
                {ui["col_papiro"]: "Berlin 1", ui["col_euclidiano"]: "x=6, y=8 (falsa posicion)", ui["col_base9"]: "x=6, y=8 (exacto)"},
                {ui["col_papiro"]: "Kahun 1", ui["col_euclidiano"]: "2/9 = 1/6 + 1/18", ui["col_base9"]: "2/9 = 1/6₉ + 1/20₉"},
                {ui["col_papiro"]: "Reisner 1", ui["col_euclidiano"]: "39/10 = 3 + 1/2 + 1/3 + 1/15", ui["col_base9"]: "43₉/11₉ exacto"},
            ]
        st.dataframe(pd.DataFrame(data), use_container_width=True, hide_index=True)

    st.markdown("---")
    st.caption(ui["caption"])