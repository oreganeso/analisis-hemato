import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import streamlit as st
from scipy import stats
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler

# Configuración de la página
st.set_page_config(
    page_title="Análisis de Valores Hematológicos",
    page_icon="🩸",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Función para limpiar datos numéricos
@st.cache_data
def clean_numeric(value):
    if pd.isna(value):
        return np.nan
    if isinstance(value, str):
        cleaned = ''.join(c for c in value if c.isdigit() or c in '.,')
        if cleaned:
            try:
                return float(cleaned.replace(',', '.'))
            except:
                return np.nan
    return value

# Función para crear gráfico Q-Q
@st.cache_data
def create_qq_plot(data, param_name):
    """Crear gráfico Q-Q para evaluar normalidad"""
    # Calcular cuantiles teóricos y muestrales
    sorted_data = np.sort(data)
    n = len(sorted_data)
    theoretical_quantiles = stats.norm.ppf(np.arange(1, n + 1) / (n + 1))
    
    # Crear el gráfico Q-Q
    fig = go.Figure()
    
    # Puntos Q-Q
    fig.add_trace(go.Scatter(
        x=theoretical_quantiles,
        y=sorted_data,
        mode='markers',
        name='Datos observados',
        marker=dict(color='blue', size=6)
    ))
    
    # Línea de referencia (distribución normal perfecta)
    min_val = min(theoretical_quantiles.min(), sorted_data.min())
    max_val = max(theoretical_quantiles.max(), sorted_data.max())
    
    fig.add_trace(go.Scatter(
        x=[min_val, max_val],
        y=[min_val * sorted_data.std() + sorted_data.mean(), 
           max_val * sorted_data.std() + sorted_data.mean()],
        mode='lines',
        name='Línea de referencia',
        line=dict(color='red', dash='dash')
    ))
    
    fig.update_layout(
        title=f'Gráfico Q-Q para {param_name}',
        xaxis_title='Cuantiles Teóricos (Distribución Normal)',
        yaxis_title='Cuantiles Observados',
        showlegend=True
    )
    
    return fig

# Función para crear histograma con KDE
@st.cache_data
def create_histogram_with_kde(data, param_name, param_unit):
    """Crear histograma con curva KDE superpuesta"""
    fig = go.Figure()
    
    # Histograma
    fig.add_trace(go.Histogram(
        x=data,
        nbinsx=20,
        name='Histograma',
        opacity=0.7,
        marker_color='lightblue',
        yaxis='y',
        histnorm='probability density'
    ))
    
    # Calcular KDE
    from scipy.stats import gaussian_kde
    kde = gaussian_kde(data)
    x_range = np.linspace(data.min(), data.max(), 100)
    kde_values = kde(x_range)
    
    # Curva KDE
    fig.add_trace(go.Scatter(
        x=x_range,
        y=kde_values,
        mode='lines',
        name='Curva KDE',
        line=dict(color='red', width=3),
        yaxis='y'
    ))
    
    # Curva normal teórica para comparación
    normal_values = stats.norm.pdf(x_range, data.mean(), data.std())
    fig.add_trace(go.Scatter(
        x=x_range,
        y=normal_values,
        mode='lines',
        name='Distribución Normal Teórica',
        line=dict(color='green', width=2, dash='dash'),
        yaxis='y'
    ))
    
    fig.update_layout(
        title=f'Histograma con KDE - {param_name}',
        xaxis_title=param_unit,
        yaxis_title='Densidad de Probabilidad',
        showlegend=True,
        barmode='overlay'
    )
    
    return fig

# Cargar y limpiar datos
@st.cache_data
def load_data():
    df = pd.read_excel('DATAVALUEHEMATOEDIT.xlsx')
    
    # Columnas hematológicas
    hematologic_cols = ['WBC', 'RBC', 'HGB', 'HCT', 'MCV', 'MCH', 'MCHC', 'RDW', 'PLT', '%L', '%M', '%G']
    
    # Limpiar datos
    for col in hematologic_cols:
        if col in df.columns:
            df[col] = df[col].apply(clean_numeric)
    
    return df

# Cargar datos
df = load_data()

# Título principal
st.title("📊 Análisis Estadístico de Valores Hematológicos")
st.markdown("---")

# Sidebar para navegación
st.sidebar.title("🔍 Navegación")
section = st.sidebar.selectbox(
    "Selecciona una sección:",
    ["Resumen General", "Análisis Individual", "Correlaciones", "Distribuciones", "Datos Demográficos"]
)

# Definir parámetros hematológicos con sus unidades
hematologic_params = {
    'WBC': 'Leucocitos (10³/μL)',
    'LYM': 'Linfocitos (10³/μL)', 
    'MID': 'Células Intermedias (10³/μL)',
    'GRAN': 'Granulocitos (10³/μL)',
    'RBC': 'Eritrocitos (10⁶/μL)',
    'HGB': 'Hemoglobina (g/dL)',
    'HCT': 'Hematocrito (%)',
    'MCV': 'Volumen Corpuscular Medio (fL)',
    'MCH': 'Hemoglobina Corpuscular Media (pg)',
    'MCHC': 'Concentración de Hemoglobina Corpuscular Media (g/dL)',
    'RDW': 'Amplitud de Distribución Eritrocitaria (%)',
    'PLT': 'Plaquetas (10³/μL)',
    '%L': 'Porcentaje de Linfocitos (%)',
    '%M': 'Porcentaje de Monocitos (%)',
    '%G': 'Porcentaje de Granulocitos (%)'
}

if section == "Resumen General":
    st.header("📈 Resumen General del Dataset")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Total de Muestras", len(df))
    
    with col2:
        st.metric("Parámetros Hematológicos", len(hematologic_params))
    
    with col3:
        valid_samples = df[list(hematologic_params.keys())].dropna().shape[0]
        st.metric("Muestras Válidas", valid_samples)
    
    st.subheader("📊 Estadísticas Descriptivas")
    
    # Crear tabla de estadísticas
    stats_df = df[list(hematologic_params.keys())].describe()
    stats_df = stats_df.round(2)
    
    st.dataframe(stats_df, use_container_width=True)
    
    # Gráfico de barras con valores promedio
    st.subheader("📊 Valores Promedio por Parámetro")
    
    means = df[list(hematologic_params.keys())].mean()
    
    fig = px.bar(
        x=list(hematologic_params.keys()),
        y=means.values,
        title="Valores Promedio de Parámetros Hematológicos",
        labels={'x': 'Parámetros', 'y': 'Valor Promedio'}
    )
    fig.update_layout(xaxis_tickangle=-45)
    st.plotly_chart(fig, use_container_width=True)

elif section == "Análisis Individual":
    st.header("🔬 Análisis Individual de Parámetros")
    
    # Selector de parámetro
    selected_param = st.selectbox(
        "Selecciona un parámetro hematológico:",
        list(hematologic_params.keys()),
        format_func=lambda x: f"{x} - {hematologic_params[x]}"
    )
    
    if selected_param:
        data = df[selected_param].dropna()
        
        # Primera fila: Estadísticas y Histograma con KDE
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader(f"📊 Estadísticas de {selected_param}")
            
            # Test de normalidad
            if len(data) > 3:
                shapiro_stat, shapiro_p = stats.shapiro(data)
                jarque_stat, jarque_p = stats.jarque_bera(data)
                
                st.write("**Tests de Normalidad:**")
                st.write(f"• Shapiro-Wilk: p = {shapiro_p:.4f}")
                st.write(f"• Jarque-Bera: p = {jarque_p:.4f}")
                
                if shapiro_p > 0.05:
                    st.success("✅ Los datos siguen una distribución normal (p > 0.05)")
                else:
                    st.warning("⚠️ Los datos NO siguen una distribución normal (p ≤ 0.05)")
            
            st.write("**Estadísticas Descriptivas:**")
            stats_dict = {
                'Promedio': data.mean(),
                'Mediana': data.median(),
                'Desviación Estándar': data.std(),
                'Mínimo': data.min(),
                'Máximo': data.max(),
                'Rango': data.max() - data.min(),
                'Coeficiente de Variación': (data.std() / data.mean()) * 100,
                'Asimetría': stats.skew(data),
                'Curtosis': stats.kurtosis(data)
            }
            
            for key, value in stats_dict.items():
                st.metric(key, f"{value:.3f}")
        
        with col2:
            st.subheader(f"📈 Histograma con KDE - {selected_param}")
            
            # Histograma con KDE
            fig_kde = create_histogram_with_kde(data, selected_param, hematologic_params[selected_param])
            st.plotly_chart(fig_kde, use_container_width=True)
        
        # Segunda fila: Box Plot y Q-Q Plot
        col3, col4 = st.columns(2)
        
        with col3:
            st.subheader(f"📦 Box Plot de {selected_param}")
            fig_box = px.box(y=data, title=f"Box Plot de {selected_param}")
            fig_box.update_layout(yaxis_title=hematologic_params[selected_param])
            st.plotly_chart(fig_box, use_container_width=True)
        
        with col4:
            st.subheader(f"📊 Gráfico Q-Q de {selected_param}")
            fig_qq = create_qq_plot(data, selected_param)
            st.plotly_chart(fig_qq, use_container_width=True)
        
        # Tercera fila: Interpretación de resultados
        st.subheader("🔍 Interpretación de Resultados")
        
        col5, col6 = st.columns(2)
        
        with col5:
            st.write("**Análisis de Distribución:**")
            
            # Análisis de asimetría
            skewness = stats.skew(data)
            if abs(skewness) < 0.5:
                skew_interpretation = "aproximadamente simétrica"
            elif skewness > 0.5:
                skew_interpretation = "sesgada hacia la derecha (cola larga a la derecha)"
            else:
                skew_interpretation = "sesgada hacia la izquierda (cola larga a la izquierda)"
            
            st.write(f"• **Asimetría**: {skewness:.3f} - La distribución es {skew_interpretation}")
            
            # Análisis de curtosis
            kurt = stats.kurtosis(data)
            if abs(kurt) < 0.5:
                kurt_interpretation = "mesocúrtica (similar a la normal)"
            elif kurt > 0.5:
                kurt_interpretation = "leptocúrtica (más puntiaguda que la normal)"
            else:
                kurt_interpretation = "platicúrtica (más plana que la normal)"
            
            st.write(f"• **Curtosis**: {kurt:.3f} - La distribución es {kurt_interpretation}")
        
        with col6:
            st.write("**Valores de Referencia Clínica:**")
            
            # Valores de referencia aproximados (estos deberían ajustarse según literatura médica)
            reference_ranges = {
                'WBC': (4.0, 11.0),
                'LYM': (1.0, 4.0),
                'MID': (0.2, 1.0),
                'GRAN': (2.0, 7.0),
                'RBC': (4.5, 5.5),
                'HGB': (13.5, 17.5),
                'HCT': (41.0, 50.0),
                'MCV': (80.0, 100.0),
                'MCH': (27.0, 32.0),
                'MCHC': (32.0, 36.0),
                'RDW': (11.5, 14.5),
                'PLT': (150.0, 450.0),
                '%L': (20.0, 50.0),
                '%M': (2.0, 10.0),
                '%G': (40.0, 75.0)
            }
            
            if selected_param in reference_ranges:
                ref_min, ref_max = reference_ranges[selected_param]
                mean_val = data.mean()
                
                st.write(f"• **Rango de referencia**: {ref_min} - {ref_max}")
                st.write(f"• **Promedio de la muestra**: {mean_val:.2f}")
                
                if ref_min <= mean_val <= ref_max:
                    st.success("✅ El promedio está dentro del rango de referencia")
                else:
                    st.warning("⚠️ El promedio está fuera del rango de referencia")
                
                # Porcentaje de valores dentro del rango
                within_range = ((data >= ref_min) & (data <= ref_max)).sum()
                percentage = (within_range / len(data)) * 100
                st.write(f"• **Valores dentro del rango**: {within_range}/{len(data)} ({percentage:.1f}%)")
            else:
                st.info("Valores de referencia no disponibles para este parámetro")

elif section == "Correlaciones":
    st.header("🔗 Análisis de Correlaciones")
    
    # Matriz de correlación
    corr_data = df[list(hematologic_params.keys())].corr()
    
    fig = px.imshow(
        corr_data,
        text_auto=True,
        aspect="auto",
        title="Matriz de Correlación entre Parámetros Hematológicos",
        color_continuous_scale="RdBu_r"
    )
    st.plotly_chart(fig, use_container_width=True)
    
    # Correlaciones más fuertes
    st.subheader("🔍 Correlaciones Más Significativas")
    
    # Obtener correlaciones sin la diagonal
    corr_pairs = []
    for i in range(len(corr_data.columns)):
        for j in range(i+1, len(corr_data.columns)):
            param1 = corr_data.columns[i]
            param2 = corr_data.columns[j]
            corr_value = corr_data.iloc[i, j]
            if not pd.isna(corr_value):
                corr_pairs.append((param1, param2, abs(corr_value), corr_value))
    
    # Ordenar por correlación absoluta
    corr_pairs.sort(key=lambda x: x[2], reverse=True)
    
    # Mostrar top 10
    st.write("**Top 10 Correlaciones Más Fuertes:**")
    for i, (param1, param2, abs_corr, corr) in enumerate(corr_pairs[:10]):
        direction = "Positiva" if corr > 0 else "Negativa"
        st.write(f"{i+1}. **{param1}** vs **{param2}**: {corr:.3f} ({direction})")

elif section == "Distribuciones":
    st.header("📊 Análisis de Distribuciones")
    
    # Selector múltiple de parámetros
    selected_params = st.multiselect(
        "Selecciona parámetros para comparar:",
        list(hematologic_params.keys()),
        default=list(hematologic_params.keys())[:4]
    )
    
    if selected_params:
        # Crear subplots
        n_params = len(selected_params)
        cols = 2
        rows = (n_params + 1) // 2
        
        fig = make_subplots(
            rows=rows, 
            cols=cols,
            subplot_titles=[f"{param} - {hematologic_params[param]}" for param in selected_params]
        )
        
        for i, param in enumerate(selected_params):
            row = i // cols + 1
            col = i % cols + 1
            
            data = df[param].dropna()
            
            fig.add_trace(
                go.Histogram(x=data, name=param, showlegend=False),
                row=row, col=col
            )
        
        fig.update_layout(height=300*rows, title_text="Distribuciones de Parámetros Hematológicos")
        st.plotly_chart(fig, use_container_width=True)
        
        # Test de normalidad
        st.subheader("🧪 Test de Normalidad (Shapiro-Wilk)")
        
        normality_results = []
        for param in selected_params:
            data = df[param].dropna()
            if len(data) > 3:  # Mínimo para el test
                stat, p_value = stats.shapiro(data)
                is_normal = "Sí" if p_value > 0.05 else "No"
                normality_results.append({
                    'Parámetro': param,
                    'Estadístico': f"{stat:.4f}",
                    'p-valor': f"{p_value:.4f}",
                    'Distribución Normal': is_normal
                })
        
        if normality_results:
            st.dataframe(pd.DataFrame(normality_results), use_container_width=True)

elif section == "Datos Demográficos":
    st.header("👥 Análisis Demográfico")
    
    # Análisis por edad
    if 'EDAD' in df.columns:
        st.subheader("📊 Distribución por Edad")
        
        edad_data = df['EDAD'].dropna()
        
        col1, col2 = st.columns(2)
        
        with col1:
            fig = px.histogram(edad_data, nbins=15, title="Distribución de Edades")
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            st.metric("Edad Promedio", f"{edad_data.mean():.1f} años")
            st.metric("Edad Mediana", f"{edad_data.median():.1f} años")
            st.metric("Rango de Edad", f"{edad_data.min():.0f} - {edad_data.max():.0f} años")
    
    # Análisis por contextura si está disponible
    if 'CONTEXTURA' in df.columns:
        st.subheader("🏃‍♂️ Distribución por Contextura")
        
        contextura_counts = df['CONTEXTURA'].value_counts()
        
        fig = px.pie(
            values=contextura_counts.values,
            names=contextura_counts.index,
            title="Distribución por Contextura Física"
        )
        st.plotly_chart(fig, use_container_width=True)

# Footer
st.markdown("---")
st.markdown("**Análisis de Valores Hematológicos** - Desarrollado para investigación de tesis")