import streamlit as st
import pandas as pd
import altair as alt
import os

# -------------------------------------------------------------------
# Configuración general de la página
# -------------------------------------------------------------------
st.set_page_config(
    page_title="Dashboard del Grupo",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Dashboard del Grupo")
st.write("Aplicación conectada a datos.csv para visualizar y agregar participantes.")


# -------------------------------------------------------------------
# Carga del archivo datos.csv
# -------------------------------------------------------------------
CSV_PATH = "datos.csv"

if not os.path.exists(CSV_PATH):
    st.error("El archivo datos.csv no se encuentra en el directorio del proyecto.")
    st.stop()

df = pd.read_csv(CSV_PATH)

# Normalización de columnas por consistencia
df.columns = df.columns.str.strip().str.replace(" ", "")

# Conversión de columnas numéricas
df["Edad"] = pd.to_numeric(df["Edad"], errors="coerce")


# -------------------------------------------------------------------
# Sidebar: Formulario para añadir nuevos participantes
# -------------------------------------------------------------------
st.sidebar.header("Añadir participante")

with st.sidebar.form("formulario"):
    nombre = st.text_input("Nombre")
    pais = st.selectbox("País", sorted(df["Pais"].unique()))
    edad = st.number_input("Edad", min_value=1, max_value=100, value=25)
    programa = st.radio("¿Sabe programar?", ["Si", "No"])
    genero_musical = st.selectbox("Género musical", sorted(df["GeneroMusical"].unique()))
    sexo = st.selectbox("Sexo", sorted(df["Sexo"].unique()))
    especializacion = st.selectbox("Especialización IA", sorted(df["EspecializacionIA"].unique()))

    submitted = st.form_submit_button("Guardar")

if submitted:
    new_entry = pd.DataFrame([{
        "Nombre": nombre,
        "Pais": pais,
        "Edad": edad,
        "Programa": programa,
        "GeneroMusical": genero_musical,
        "Sexo": sexo,
        "EspecializacionIA": especializacion
    }])

    df = pd.concat([df, new_entry], ignore_index=True)
    df.to_csv(CSV_PATH, index=False)

    st.sidebar.success("Datos añadidos correctamente.")
    st.rerun()

    # -------------------------------------------------------------------
# Secciones principales organizadas en pestañas
# -------------------------------------------------------------------
tab_datos, tab_graficos, tab_filtros = st.tabs([
    "Datos",
    "Gráficos",
    "Filtros"
])


# -------------------------------------------------------------------
# TAB: Visualización de datos completos
# -------------------------------------------------------------------
with tab_datos:
    st.subheader("Datos del grupo")
    st.dataframe(df, width="stretch")


# -------------------------------------------------------------------
# TAB: Gráficos principales
# -------------------------------------------------------------------
with tab_graficos:

    col1, col2 = st.columns(2)

    # Gráfico: Participantes por país
    with col1:
        st.subheader("Participantes por país")
        chart_paises = (
            alt.Chart(df)
            .mark_bar()
            .encode(
                x=alt.X("Pais:N", title="País", sort="-y"),
                y=alt.Y("count():Q", title="Cantidad"),
                tooltip=["Pais", "count()"]
            )
        )
        st.altair_chart(chart_paises, width="stretch")

    # Gráfico: Distribución de edades
    with col2:
        st.subheader("Distribución de edades")
        chart_edades = (
            alt.Chart(df)
            .mark_bar()
            .encode(
                x=alt.X("Edad:Q", bin=True, title="Edad"),
                y=alt.Y("count():Q", title="Cantidad"),
                tooltip=["Edad", "count()"]
            )
        )
        st.altair_chart(chart_edades, width="stretch")

    # Gráfico: Géneros musicales
    st.subheader("Géneros musicales favoritos")
    chart_musica = (
        alt.Chart(df)
        .mark_bar()
        .encode(
            x=alt.X("GeneroMusical:N", title="Género musical"),
            y=alt.Y("count():Q", title="Cantidad"),
            tooltip=["GeneroMusical", "count()"]
        )
    )
    st.altair_chart(chart_musica, width="stretch")

    # -------------------------------------------------------------------
# TAB: Filtros dinámicos
# -------------------------------------------------------------------
with tab_filtros:

    st.subheader("Filtrar por país")
    pais_seleccionado = st.selectbox("País", sorted(df["Pais"].unique()))

    df_filtrado = df[df["Pais"] == pais_seleccionado]

    st.write(f"Participantes de {pais_seleccionado}")
    st.dataframe(df_filtrado, width="stretch")

    st.write("Géneros musicales en este país")
    chart_filtrado = (
        alt.Chart(df_filtrado)
        .mark_bar()
        .encode(
            x=alt.X("GeneroMusical:N", title="Género musical"),
            y=alt.Y("count():Q", title="Cantidad"),
            tooltip=["GeneroMusical", "count()"]
        )
    )
    st.altair_chart(chart_filtrado, width="stretch")