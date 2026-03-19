import streamlit as st

st.set_page_config(
    page_title="Proyecto Integrador - Analítica de Datos",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
    <style>
    .main {
        background-color: #f8f9fa;
    }
    .stAlert {
        border-radius: 10px;
    }
    </style>
    """, unsafe_allow_html=True)

st.title("Proyecto Integrador: Analitica de Datos")
st.subheader("Analisis Exploratorio de Datos con Streamlit y Pandas")

st.divider()

col1, col2 = st.columns([2, 1])

with col1:
    st.header("Introduccion")
    st.write(
        """
        Este proyecto analiza datos de accidentalidad vial reportados en municipios de Antioquia.
        El objetivo es aplicar un Analisis Exploratorio de Datos (EDA) para comprender la calidad
        de la informacion, identificar patrones numericos basicos y redactar conclusiones.
        """
    )

with col2:
    st.info("Dato clave: en EDA, gran parte del trabajo se concentra en entender estructura y calidad de los datos.")

st.header("Objetivos del Proyecto")

obj_gen, obj_esp = st.columns(2)

with obj_gen:
    st.subheader("Objetivo general")
    st.markdown("""
    - Desarrollar una aplicacion web interactiva que permita cargar un CSV, explorar su contenido y documentar hallazgos del EDA.
    """)

with obj_esp:
    st.subheader("Objetivos especificos")
    st.markdown("""
    - Cargar datos desde archivo CSV con Streamlit.
    - Mostrar vista previa, dimensiones, tipos de datos y valores nulos.
    - Presentar estadisticas descriptivas para apoyar la interpretacion.
    - Elaborar conclusiones finales en un reporte en formato Markdown.
    """)

st.divider()

st.header("Equipo de trabajo")

integrantes = [
    {"nombre": "Samuel Martinez", "rol": "Lider y Back", "emoji": "1"},
    {"nombre": "Santiago Avendaño", "rol": "Front", "emoji": "2"},
    {"nombre": "Juan Diego Cano", "rol": "Back", "emoji": "3"},
    {"nombre": "Juan Diego Monsalve", "rol": "Front", "emoji": "4"},
]

cols = st.columns(len(integrantes))

for i, persona in enumerate(integrantes):
    with cols[i]:
        st.markdown(f"""
        ### {persona['emoji']}. {persona['nombre']}
        **Rol:** {persona['rol']}
        """)

st.divider()

st.header("Tecnologias")

tech_col1, tech_col2, tech_col3 = st.columns(3)

with tech_col1:
    st.markdown("### Python")
    st.write("Lenguaje base para el procesamiento y lógica del proyecto.")

with tech_col2:
    st.markdown("### Pandas")
    st.write("Librería líder para manipulación y análisis de estructuras de datos.")

with tech_col3:
    st.markdown("### Streamlit")
    st.write("Framework para la creación de aplicaciones web interactivas de datos.")

st.sidebar.success("Usa el menu lateral para navegar por las paginas del proyecto.")
st.sidebar.markdown("---")
st.sidebar.write("Proyecto integrador de analitica - 2026")

