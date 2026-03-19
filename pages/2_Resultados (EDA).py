import streamlit as st

st.set_page_config(
    page_title="Plantilla de Resultados - Proyecto Analitica",
    page_icon="📝",
    layout="wide"
)

st.title("Plantilla de Entrega: Resultados del EDA")
st.markdown("""
### Instrucciones
Utiliza esta página para documentar tus hallazgos. Completa cada sección basándote en lo que descubriste en la pestaña de **Análisis Exploratorio**.
Al finalizar, puedes previsualizar tu reporte consolidado.
""")

st.divider()

with st.container():
    st.header("1. Identificacion y contexto")
    contexto = st.text_area(
        "¿De qué se trata el dataset? (Deducción del origen, tema y propósito)",
        placeholder="Ej: El dataset trata sobre accidentes de tránsito en Antioquia durante el año 2023...",
        height=150
    )

    st.header("2. Calidad de los datos")
    calidad = st.text_area(
        "¿Qué encontraste sobre los datos faltantes y la limpieza?",
        placeholder="Ej: Se observó que la columna 'Causa' tiene un 20% de nulos, lo cual podría sesgar...",
        height=150
    )

    st.header("3. Hallazgos estadisticos clave")
    estadisticas = st.text_area(
        "Interpretación de los números y categorías principales (Medias, modas, etc.)",
        placeholder="Ej: La mayoría de incidentes ocurren en el municipio de Medellín (Moda) con un promedio diario de...",
        height=150
    )

    st.header("4. Conclusion final")
    conclusion = st.text_area(
        "¿Cuál es el mensaje principal que nos dan estos datos?",
        placeholder="Ej: El dataset revela una alta concentración de eventos en áreas urbanas...",
        height=100
    )

st.divider()

if st.button("🚀 Generar Previsualización del Reporte"):
    if contexto and calidad and estadisticas and conclusion:
        st.success("Reporte generado exitosamente")
        
        reporte_md = f"""
        # Reporte de Analisis Exploratorio de Datos
        
        ## 1. Identificación y Contexto
        {contexto}
        
        ## 2. Calidad de los Datos
        {calidad}
        
        ## 3. Hallazgos Estadísticos Clave
        {estadisticas}
        
        ## 4. Conclusión Final
        {conclusion}
        
        ---
        *Generado por el modulo de resultados - Proyecto Integrador*
        """
        
        st.markdown(reporte_md)
        st.download_button(
            label="📥 Descargar Reporte (.md)",
            data=reporte_md,
            file_name="reporte_eda_estudiante.md",
            mime="text/markdown"
        )
    else:
        st.warning("Por favor, completa todas las secciones antes de generar el reporte.")

st.sidebar.info("Esta es tu hoja de trabajo. Analiza bien los datos antes de redactar conclusiones.")
st.sidebar.markdown("---")
st.sidebar.write("Plantilla de resultados - 2026")

with st.expander("Ver ejemplo de redaccion del reporte"):
    ejemplo_reporte = """
## 1. Identificacion y contexto
El dataset contiene reportes de accidentes de transito en municipios con convenio con la Gerencia de Seguridad Vial de Antioquia. Cada fila representa un evento reportado y las columnas describen variables de ubicacion, caracterizacion del accidente y datos administrativos.

## 2. Calidad de los datos
Se identifican valores nulos en algunas columnas, lo cual sugiere faltantes de captura o variables no aplicables para todos los casos. Antes de analisis mas avanzados, conviene depurar columnas con muchos nulos y estandarizar categorias de texto para evitar duplicidades.

## 3. Hallazgos estadisticos clave
El analisis descriptivo permite identificar la magnitud de registros y la distribucion general de las variables numericas. En las variables categoricas, la moda evidencia las categorias mas frecuentes, utiles para priorizar acciones de seguridad vial en territorios o condiciones recurrentes.

## 4. Conclusion final
El EDA confirma que el dataset es util para analisis inicial de accidentalidad vial y toma de decisiones basadas en evidencia. Como siguiente paso, se recomienda profundizar en analisis temporal y segmentacion por municipio para focalizar estrategias de prevencion.
    """.strip()
    st.markdown(ejemplo_reporte)
