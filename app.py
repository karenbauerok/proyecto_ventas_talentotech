import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

# --- CONFIGURACIÓN DE LA PÁGINA ---
# layout="wide" hace que la web ocupe toda la pantalla, ideal para dashboards
st.set_page_config(page_title="Reporte Comercial y Marketing", layout="wide")

st.title("📊 Dashboard Comercial: Análisis de Ventas y Campañas")
st.markdown("Tablero interactivo para el seguimiento de métricas clave, detección de patrones de compra y evaluación del impacto presupuestario de las campañas.")
st.divider()

# --- CARGA DE DATOS ---
@st.cache_data
def load_data():
    return pd.read_csv('datos_presentacion.csv')

df = load_data()

# --- PANEL LATERAL (FILTROS) ---
st.sidebar.header("⚙️ Filtros de Análisis")
st.sidebar.markdown("Usá este panel para segmentar los datos de toda la presentación.")

# Creamos un filtro múltiple por categoría
categorias_unicas = df['categoria'].unique().tolist()
categorias_seleccionadas = st.sidebar.multiselect(
    "Filtrar por Categoría de Producto:",
    options=categorias_unicas,
    default=categorias_unicas # Por defecto, muestra todas
)

# Filtramos el DataFrame maestro según lo que elija el usuario
df_filtrado = df[df['categoria'].isin(categorias_seleccionadas)]


# ==========================================
# SECCIÓN 1: KPIs (MÉTRICAS PRINCIPALES)
# ==========================================
st.header("📈 Resumen de Rendimiento")

# Dividimos la pantalla en 3 columnas para poner las tarjetas numéricas
col1, col2, col3 = st.columns(3)

# Calculamos las métricas en base a los datos filtrados
ingresos_totales = df_filtrado['total_venta'].sum()
ticket_promedio = df_filtrado['total_venta'].mean()
total_operaciones = df_filtrado.shape[0]

# Renderizamos las métricas
col1.metric("Ingresos Totales", f"${ingresos_totales:,.0f}")
col2.metric("Ticket Promedio", f"${ticket_promedio:,.2f}")
col3.metric("Total de Operaciones", f"{total_operaciones}")

st.divider()

# ==========================================
# SECCIÓN 2: HALLAZGOS DEL EDA (SEABORN)
# ==========================================
st.header("1. Análisis Exploratorio: Tendencias y Patrones")

# Volvemos a dividir en 2 columnas para poner los gráficos del EDA lado a lado
col_eda1, col_eda2 = st.columns(2)

with col_eda1:
    st.subheader("Evolución Mensual")
    # Gráfico de líneas temporal
    df_filtrado['mes_tendencia'] = pd.to_datetime(df_filtrado['fecha_venta']).dt.to_period('M').astype(str)
    tendencia = df_filtrado.groupby('mes_tendencia')['total_venta'].sum().reset_index()
    
    fig_tendencia, ax1 = plt.subplots(figsize=(6, 4))
    sns.lineplot(data=tendencia, x='mes_tendencia', y='total_venta', marker='o', color='teal', ax=ax1)
    ax1.set_xlabel("Mes")
    ax1.set_ylabel("Ventas ($)")
    plt.xticks(rotation=45)
    st.pyplot(fig_tendencia)

with col_eda2:
    st.subheader("Top Productos por Canal")
    # Gráfico de patrones
    patrones = df_filtrado.groupby(['producto', 'canal'])['total_venta'].sum().reset_index()
    top_patrones = patrones.sort_values(by='total_venta', ascending=False).head(5) # Top 5 para que entre bien
    
    fig_patrones, ax2 = plt.subplots(figsize=(6, 4))
    sns.barplot(data=top_patrones, x='total_venta', y='producto', hue='canal', dodge=False, palette='viridis', ax=ax2)
    ax2.set_xlabel("Ventas ($)")
    ax2.set_ylabel("")
    st.pyplot(fig_patrones)

st.divider()

# ==========================================
# SECCIÓN 3: CONSOLIDACIÓN DE DATOS (PLOTLY)
# ==========================================
st.header("2. Impacto de Campañas (Interactivo)")
st.markdown("**Insight:** Variación en el volumen de ingresos al transaccionar dentro o fuera de vigencia de campaña.")

df_plot = df_filtrado.groupby(['en_campanha', 'categoria'])['total_venta'].sum().reset_index()
df_plot['en_campanha'] = df_plot['en_campanha'].replace({True: 'En Campaña', 'True': 'En Campaña', False: 'Fuera de Campaña', 'False': 'Fuera de Campaña'})

fig_interactiva = px.bar(
    df_plot, 
    x='en_campanha', 
    y='total_venta', 
    color='categoria', 
    barmode='group', 
    text_auto='.2s', 
    labels={'en_campanha': 'Estado', 'total_venta': 'Ingresos Totales ($)', 'categoria': 'Categoría'},
    color_discrete_sequence=px.colors.qualitative.Set2
)
fig_interactiva.update_traces(textposition='outside')
st.plotly_chart(fig_interactiva, use_container_width=True)