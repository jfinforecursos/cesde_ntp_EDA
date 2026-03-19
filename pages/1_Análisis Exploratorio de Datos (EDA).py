import streamlit as st
import pandas as pd
from pathlib import Path

st.set_page_config(page_title="Analisis Exploratorio de Datos (EDA)", layout="wide")

st.title("Analisis Exploratorio de Datos (EDA)")
st.markdown(
    """
    En esta pagina puedes cargar un archivo CSV y revisar su estructura, calidad y estadisticas
    descriptivas sin usar graficos, tal como se solicita en la guia del proyecto.
    """
)

with st.sidebar:
    st.header("Guia de trabajo")
    st.info(
        """
        1. Carga un CSV.
        2. Revisa vista previa y dimensiones.
        3. Verifica tipos de datos y valores nulos.
        4. Interpreta estadisticas descriptivas.
        """
    )
    st.warning("Regla del proyecto: no usar graficos en esta pagina.")

uploaded_file = st.file_uploader("Sube un archivo CSV para analizar", type="csv")

default_csv_path = Path(__file__).resolve().parents[1] / (
    "Accidentes_de_tránsito_reportados_en_los_municipios_que_tienen_convenio_con_la_"
    "Gerencia_de_Seguridad_Vial_de_Antioquia_20260309.csv"
)
use_default_data = st.checkbox("Usar el CSV local del proyecto", value=False)

@st.cache_data
def load_data(file):
    try:
        return pd.read_csv(file)
    except Exception as e:
        st.error(f"Error al cargar el archivo: {e}")
        return None

df = None
if uploaded_file is not None:
    df = load_data(uploaded_file)
    if df is not None:
        st.success("Archivo cargado correctamente.")
elif use_default_data:
    if default_csv_path.exists():
        df = load_data(default_csv_path)
        if df is not None:
            st.success("Se cargo el CSV local del proyecto.")
    else:
        st.error("No se encontro el CSV local del proyecto.")

if df is not None:
    st.header("1. Vista previa de los datos")
    st.dataframe(df.head())

    st.header("2. Dimensiones del dataset")
    st.write(f"Filas: **{df.shape[0]}**")
    st.write(f"Columnas: **{df.shape[1]}**")

    st.header("3. Tipos de datos por columna")
    dtypes_df = df.dtypes.reset_index()
    dtypes_df.columns = ["columna", "tipo_dato"]
    st.dataframe(dtypes_df)

    st.header("4. Valores nulos")
    nulos = df.isnull().sum().reset_index()
    nulos.columns = ["columna", "nulos"]
    nulos["porcentaje_nulos"] = (nulos["nulos"] / len(df) * 100).round(2)
    st.dataframe(nulos)

    st.header("5. Estadisticas descriptivas")
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Variables numericas")
        num_desc = df.describe(include=["number"])
        if not num_desc.empty:
            st.dataframe(num_desc)
        else:
            st.info("No hay columnas numericas para resumir.")
    with col2:
        st.subheader("Variables categoricas")
        cat_desc = df.describe(exclude=["number"])
        if not cat_desc.empty:
            st.dataframe(cat_desc)
        else:
            st.info("No hay columnas categoricas para resumir.")
else:
    st.warning("Sube un archivo CSV o activa la opcion de usar el CSV local.")

