import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

# --- CONFIGURACIÓN DE LA PÁGINA ---
# Agregamos initial_sidebar_state para variar la configuración
st.set_page_config(page_title="Tablero de Control Comercial", layout="wide", initial_sidebar_state="expanded")

st.title("🛒 Tablero de Control: Ventas y Efectividad de Campañas")
st.markdown("Visualización interactiva para monitorear el desempeño de ventas, identificar tendencias de consumo y medir el retorno de las campañas de marketing.")
st.divider()

# --- CARGA DE DATOS ---
@st.cache_data
def load_data():
    return pd.read_csv('datos_presentacion.csv')

df = load_data()

# --- PANEL LATERAL (FILTROS) ---
st.sidebar.header("🔍 Panel de Segmentación")
st.sidebar.markdown("Seleccioná las categorías para actualizar los gráficos en tiempo real.")

# Creamos un filtro múltiple por categoría
categorias_unicas = df['categoria'].unique().tolist()
categorias_seleccionadas = st.sidebar.multiselect(
    "Categorías a visualizar:",
    options=categorias_unicas,
    default=categorias_unicas
)

# Filtramos el DataFrame maestro
df_filtrado = df[df['categoria'].isin(categorias_seleccionadas)]


# ==========================================
# SECCIÓN 1: KPIs (MÉTRICAS PRINCIPALES)
# ==========================================
st.header("🎯 Indicadores Clave (KPIs)")

col1, col2, col3 = st.columns(3)

# Calculamos las métricas
ingresos_totales = df_filtrado['total_venta'].sum()
ticket_promedio = df_filtrado['total_venta'].mean()
total_operaciones = df_filtrado.shape[0]

# Renderizamos las métricas con nuevos nombres y emojis
col1.metric("💰 Facturación Total", f"${ingresos_totales:,.0f}")
col2.metric("💳 Ticket Promedio", f"${ticket_promedio:,.2f}")
col3.metric("📦 Cantidad de Ventas", f"{total_operaciones}")

st.divider()

# ==========================================
# SECCIÓN 2: HALLAZGOS DEL EDA (SEABORN)
# ==========================================
st.header("1. Exploración Temporal y de Canales")

col_eda1, col_eda2 = st.columns(2)

with col_eda1:
    st.subheader("Trayectoria de Ventas Mensuales")
    df_filtrado['mes_tendencia'] = pd.to_datetime(df_filtrado['fecha_venta']).dt.to_period('M').astype(str)
    tendencia = df_filtrado.groupby('mes_tendencia')['total_venta'].sum().reset_index()
    
    fig_tendencia, ax1 = plt.subplots(figsize=(6, 4))
    # Cambiamos el color a 'crimson', el marcador a cuadrados ('s') y sumamos una grilla
    sns.lineplot(data=tendencia, x='mes_tendencia', y='total_venta', marker='s', color='crimson', linewidth=2.5, ax=ax1)
    ax1.set_xlabel("Período Mensual")
    ax1.set_ylabel("Facturación ($)")
    plt.xticks(rotation=45)
    ax1.grid(axis='y', linestyle='--', alpha=0.7) 
    st.pyplot(fig_tendencia)

with col_eda2:
    st.subheader("Productos Estrella según Canal")
    patrones = df_filtrado.groupby(['producto', 'canal'])['total_venta'].sum().reset_index()
    # En lugar de mostrar un Top 5, mostramos un Top 7 para que los datos varíen un poco
    top_patrones = patrones.sort_values(by='total_venta', ascending=False).head(7) 
    
    fig_patrones, ax2 = plt.subplots(figsize=(6, 4))
    # Cambiamos la paleta de 'viridis' a 'magma'
    sns.barplot(data=top_patrones, x='total_venta', y='producto', hue='canal', dodge=False, palette='magma', ax=ax2)
    ax2.set_xlabel("Facturación ($)")
    ax2.set_ylabel("")
    st.pyplot(fig_patrones)

st.divider()

# ==========================================
# SECCIÓN 3: CONSOLIDACIÓN DE DATOS (PLOTLY)
# ==========================================
st.header("2. Rendimiento de las Campañas (Vista Dinámica)")
st.markdown("**Observación:** Diferencia de facturación lograda cuando hay campañas activas vs. períodos sin campañas.")

df_plot = df_filtrado.groupby(['en_campanha', 'categoria'])['total_venta'].sum().reset_index()
# Cambiamos el texto de las variables categóricas
df_plot['en_campanha'] = df_plot['en_campanha'].replace({True: 'Con Campaña', 'True': 'Con Campaña', False: 'Sin Campaña', 'False': 'Sin Campaña'})

fig_interactiva = px.bar(
    df_plot, 
    x='en_campanha', 
    y='total_venta', 
    color='categoria', 
    barmode='stack', # Cambiamos de barras agrupadas a barras apiladas ('stack')
    text_auto='.2s', 
    labels={'en_campanha': 'Condición', 'total_venta': 'Facturación ($)', 'categoria': 'Categoría'},
    color_discrete_sequence=px.colors.qualitative.Pastel, # Nueva paleta de colores
    template='plotly_white' # Agregamos un fondo blanco limpio
)
# Ponemos el texto por dentro de la barra porque ahora están apiladas
fig_interactiva.update_traces(textposition='inside') 
st.plotly_chart(fig_interactiva, use_container_width=True)