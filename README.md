# 📊 Superstore Dashboard — Streamlit + Plotly

Dashboard interactivo construido para la Clase 13 (Parte II) de Data Analytics con Python.

Reutiliza las visualizaciones de Plotly generadas en el notebook de la clase anterior, llevándolas a una **app web interactiva** con Streamlit.

## Contenido del dashboard

- 🔢 Tarjetas KPI (ventas, profit, órdenes, margen)
- 📈 Serie de tiempo de ventas (una línea por año)
- 📊 Barras de ventas/profit por categoría (agrupado / apilado, con switch)
- 🍩 Donut de ventas por segmento de cliente
- 🗺️ Mapa coroplético de ventas por estado (EE.UU.)
- 📋 Tabla resumen categoría × segmento

## Filtros disponibles (sidebar)

- **Año** — selector único, incluye opción "Todos"
- **Categoría** — selección múltiple

## Cómo correr la app en local

```bash
# 1. Instalar dependencias
pip install -r requirements.txt

# 2. Correr la app
streamlit run app.py
```

Esto abre automáticamente `http://localhost:8501` en el navegador.

## Cómo subir a GitHub

```bash
git init
git add app.py requirements.txt README.md
git commit -m "Dashboard Superstore con Streamlit"
git remote add origin https://github.com/TU-USUARIO/superstore-dashboard.git
git branch -M main
git push -u origin main
```

## Cómo desplegar gratis en Streamlit Community Cloud

1. Entrar a [share.streamlit.io](https://share.streamlit.io)
2. Iniciar sesión con tu cuenta de GitHub
3. Clic en **"New app"**
4. Elegir el repositorio, la rama (`main`) y el archivo principal (`app.py`)
5. Clic en **"Deploy"**

En 1-2 minutos vas a tener una URL pública del estilo `tu-app.streamlit.app` para compartir.

## Dataset

[Sample Superstore Dataset](https://www.kaggle.com/datasets/vivek468/superstore-dataset-final) — cargado dinámicamente desde Google Drive con `@st.cache_data` para evitar recargas innecesarias en cada interacción.
