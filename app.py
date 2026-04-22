import streamlit as st
import pandas as pd

st.title("Calculadora de Tabla de Verdad (A y B)")

# ----------- FUNCIONES ----------- #

def convertir_expresion(expr):
    
    # Negación
    expr = expr.replace("¬", " not ")
    
    # Conjunción
    expr = expr.replace("∧", " and ")
    
    # Disyunción
    expr = expr.replace("∨", " or ")
    
    # Condicional (→)
    expr = expr.replace("→", " <= ")
    
    # Bicondicional (↔)
    expr = expr.replace("↔", " == ")
    
    return expr


def evaluar_tabla(expr):

    A_vals = [0, 0, 1, 1]
    B_vals = [0, 1, 0, 1]

    expr_python = convertir_expresion(expr)

    resultados = []

    for A, B in zip(A_vals, B_vals):

        contexto = {
            "A": bool(A),
            "B": bool(B)
        }

        try:
            resultado = eval(expr_python, {}, contexto)
            resultado = int(resultado)
        except:
            resultado = "Error"

        resultados.append(resultado)

    df = pd.DataFrame({
        "A": A_vals,
        "B": B_vals,
        "Resultado": resultados
    })

    return df


# ----------- BOTONES ----------- #

if "expr" not in st.session_state:
    st.session_state.expr = ""

def agregar(valor):
    st.session_state.expr += valor

def borrar():
    st.session_state.expr = ""

st.subheader("Botones")

col1, col2, col3, col4 = st.columns(4)

with col1:
    if st.button("A"):
        agregar("A")

with col2:
    if st.button("B"):
        agregar("B")

with col3:
    if st.button("¬"):
        agregar("¬")

with col4:
    if st.button("∧"):
        agregar("∧")


col5, col6, col7, col8 = st.columns(4)

with col5:
    if st.button("∨"):
        agregar("∨")

with col6:
    if st.button("→"):
        agregar("→")

with col7:
    if st.button("↔"):
        agregar("↔")

with col8:
    if st.button("("):
        agregar("(")


col9, col10 = st.columns(2)

with col9:
    if st.button(")"):
        agregar(")")

with col10:
    if st.button("Borrar"):
        borrar()


# ----------- EXPRESIÓN ----------- #

st.subheader("Expresión lógica")

expresion = st.text_input(
    "Ingrese la expresión:",
    value=st.session_state.expr
)

# ----------- TABLA ----------- #

if expresion:

    tabla = evaluar_tabla(expresion)

    st.subheader("Tabla de Verdad")

    st.dataframe(tabla)

    # Descargar CSV
    csv = tabla.to_csv(index=False).encode('utf-8')

    st.download_button(
        label="Descargar CSV",
        data=csv,
        file_name="tabla_verdad_AB.csv",
        mime="text/csv"
    )