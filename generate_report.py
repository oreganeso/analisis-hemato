import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import plotly.offline as pyo
from scipy import stats
import warnings
warnings.filterwarnings('ignore')

def clean_numeric(value):
    """Función para limpiar y convertir valores numéricos"""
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

def load_and_clean_data():
    """Cargar y limpiar los datos"""
    df = pd.read_excel('DATAVALUEHEMATOEDIT.xlsx')
    
    # Columnas hematológicas
    hematologic_cols = ['WBC', 'RBC', 'HGB', 'HCT', 'MCV', 'MCH', 'MCHC', 'RDW', 'PLT', '%L', '%M', '%G']
    
    # Limpiar datos
    for col in hematologic_cols:
        if col in df.columns:
            df[col] = df[col].apply(clean_numeric)
    
    return df

def generate_html_report():
    """Generar reporte HTML completo"""
    
    # Cargar datos
    df = load_and_clean_data()
    
    # Parámetros hematológicos con unidades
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
    
    # Crear HTML
    html_content = """
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Análisis de Valores Hematológicos</title>
        <script src="https://cdn.plot.ly/plotly-latest.min.js"></script>
        <style>
            body {
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                margin: 0;
                padding: 20px;
                background-color: #f5f5f5;
            }
            .container {
                max-width: 1200px;
                margin: 0 auto;
                background-color: white;
                padding: 30px;
                border-radius: 10px;
                box-shadow: 0 0 20px rgba(0,0,0,0.1);
            }
            h1 {
                color: #2c3e50;
                text-align: center;
                margin-bottom: 30px;
                border-bottom: 3px solid #3498db;
                padding-bottom: 10px;
            }
            h2 {
                color: #34495e;
                margin-top: 40px;
                margin-bottom: 20px;
            }
            .metrics {
                display: flex;
                justify-content: space-around;
                margin: 30px 0;
                flex-wrap: wrap;
            }
            .metric {
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                padding: 20px;
                border-radius: 10px;
                text-align: center;
                margin: 10px;
                min-width: 150px;
            }
            .metric h3 {
                margin: 0;
                font-size: 2em;
            }
            .metric p {
                margin: 5px 0 0 0;
                opacity: 0.9;
            }
            .plot-container {
                margin: 30px 0;
                padding: 20px;
                background-color: #fafafa;
                border-radius: 8px;
            }
            table {
                width: 100%;
                border-collapse: collapse;
                margin: 20px 0;
            }
            th, td {
                border: 1px solid #ddd;
                padding: 12px;
                text-align: center;
            }
            th {
                background-color: #3498db;
                color: white;
            }
            tr:nth-child(even) {
                background-color: #f2f2f2;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🩸 Análisis Estadístico de Valores Hematológicos</h1>
    """
    
    # Métricas generales
    total_samples = len(df)
    valid_samples = df[list(hematologic_params.keys())].dropna().shape[0]
    
    html_content += f"""
            <div class="metrics">
                <div class="metric">
                    <h3>{total_samples}</h3>
                    <p>Total de Muestras</p>
                </div>
                <div class="metric">
                    <h3>{len(hematologic_params)}</h3>
                    <p>Parámetros Hematológicos</p>
                </div>
                <div class="metric">
                    <h3>{valid_samples}</h3>
                    <p>Muestras Válidas</p>
                </div>
            </div>
    """
    
    # Estadísticas descriptivas
    stats_df = df[list(hematologic_params.keys())].describe()
    
    html_content += """
            <h2>📊 Estadísticas Descriptivas</h2>
            <table>
                <tr>
                    <th>Parámetro</th>
                    <th>Media</th>
                    <th>Desv. Estándar</th>
                    <th>Mínimo</th>
                    <th>Máximo</th>
                    <th>Mediana</th>
                </tr>
    """
    
    for param in hematologic_params.keys():
        if param in stats_df.columns:
            mean_val = stats_df.loc['mean', param]
            std_val = stats_df.loc['std', param]
            min_val = stats_df.loc['min', param]
            max_val = stats_df.loc['max', param]
            median_val = stats_df.loc['50%', param]
            
            html_content += f"""
                <tr>
                    <td><strong>{param}</strong><br><small>{hematologic_params[param]}</small></td>
                    <td>{mean_val:.2f}</td>
                    <td>{std_val:.2f}</td>
                    <td>{min_val:.2f}</td>
                    <td>{max_val:.2f}</td>
                    <td>{median_val:.2f}</td>
                </tr>
            """
    
    html_content += "</table>"
    
    # Gráfico de valores promedio
    means = df[list(hematologic_params.keys())].mean()
    
    fig1 = px.bar(
        x=list(hematologic_params.keys()),
        y=means.values,
        title="Valores Promedio de Parámetros Hematológicos",
        labels={'x': 'Parámetros', 'y': 'Valor Promedio'}
    )
    fig1.update_layout(xaxis_tickangle=-45, height=500)
    
    html_content += f"""
            <h2>📈 Valores Promedio por Parámetro</h2>
            <div class="plot-container">
                <div id="plot1"></div>
            </div>
            <script>
                Plotly.newPlot('plot1', {fig1.to_json()});
            </script>
    """
    
    # Matriz de correlación
    corr_data = df[list(hematologic_params.keys())].corr()
    
    fig2 = px.imshow(
        corr_data,
        text_auto=True,
        aspect="auto",
        title="Matriz de Correlación entre Parámetros Hematológicos",
        color_continuous_scale="RdBu_r"
    )
    fig2.update_layout(height=600)
    
    html_content += f"""
            <h2>🔗 Matriz de Correlación</h2>
            <div class="plot-container">
                <div id="plot2"></div>
            </div>
            <script>
                Plotly.newPlot('plot2', {fig2.to_json()});
            </script>
    """
    
    # Distribuciones (histogramas)
    n_params = len(hematologic_params)
    cols = 3
    rows = (n_params + cols - 1) // cols
    
    fig3 = make_subplots(
        rows=rows, 
        cols=cols,
        subplot_titles=[f"{param}" for param in hematologic_params.keys()]
    )
    
    for i, param in enumerate(hematologic_params.keys()):
        row = i // cols + 1
        col = i % cols + 1
        
        data = df[param].dropna()
        
        fig3.add_trace(
            go.Histogram(x=data, name=param, showlegend=False),
            row=row, col=col
        )
    
    fig3.update_layout(height=300*rows, title_text="Distribuciones de Parámetros Hematológicos")
    
    html_content += f"""
            <h2>📊 Distribuciones de Parámetros</h2>
            <div class="plot-container">
                <div id="plot3"></div>
            </div>
            <script>
                Plotly.newPlot('plot3', {fig3.to_json()});
            </script>
    """
    
    # Análisis demográfico si hay datos de edad
    if 'EDAD' in df.columns:
        edad_data = df['EDAD'].dropna()
        
        fig4 = px.histogram(edad_data, nbins=15, title="Distribución de Edades")
        fig4.update_layout(height=400)
        
        html_content += f"""
                <h2>👥 Análisis Demográfico</h2>
                <div class="metrics">
                    <div class="metric">
                        <h3>{edad_data.mean():.1f}</h3>
                        <p>Edad Promedio (años)</p>
                    </div>
                    <div class="metric">
                        <h3>{edad_data.median():.1f}</h3>
                        <p>Edad Mediana (años)</p>
                    </div>
                    <div class="metric">
                        <h3>{edad_data.min():.0f} - {edad_data.max():.0f}</h3>
                        <p>Rango de Edad (años)</p>
                    </div>
                </div>
                <div class="plot-container">
                    <div id="plot4"></div>
                </div>
                <script>
                    Plotly.newPlot('plot4', {fig4.to_json()});
                </script>
        """
    
    html_content += """
            <hr style="margin: 50px 0;">
            <p style="text-align: center; color: #7f8c8d;">
                <strong>Análisis de Valores Hematológicos</strong> - Desarrollado para investigación de tesis
            </p>
        </div>
    </body>
    </html>
    """
    
    # Guardar archivo HTML
    with open('reporte_hematologico.html', 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    print("✅ Reporte HTML generado exitosamente: reporte_hematologico.html")
    print("📊 Estadísticas del dataset:")
    print(f"   - Total de muestras: {total_samples}")
    print(f"   - Parámetros analizados: {len(hematologic_params)}")
    print(f"   - Muestras válidas: {valid_samples}")

if __name__ == "__main__":
    generate_html_report()