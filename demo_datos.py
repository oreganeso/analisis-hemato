import pandas as pd
import numpy as np

def mostrar_resumen_datos():
    """Muestra un resumen rápido de los datos hematológicos"""
    
    print("🩸 ANÁLISIS DE VALORES HEMATOLÓGICOS")
    print("=" * 50)
    
    # Cargar datos
    df = pd.read_excel('DATAVALUEHEMATOEDIT.xlsx')
    
    # Función para limpiar datos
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
    
    # Parámetros hematológicos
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
    
    # Limpiar datos
    hematologic_cols = ['WBC', 'RBC', 'HGB', 'HCT', 'MCV', 'MCH', 'MCHC', 'RDW', 'PLT', '%L', '%M', '%G']
    for col in hematologic_cols:
        if col in df.columns:
            df[col] = df[col].apply(clean_numeric)
    
    print(f"📊 INFORMACIÓN GENERAL:")
    print(f"   • Total de muestras: {len(df)}")
    print(f"   • Parámetros analizados: {len(hematologic_params)}")
    print(f"   • Muestras con datos válidos: {df[list(hematologic_params.keys())].dropna().shape[0]}")
    print()
    
    print("📈 ESTADÍSTICAS PRINCIPALES:")
    print("-" * 70)
    print(f"{'Parámetro':<8} {'Unidad':<35} {'Promedio':<10} {'Min':<8} {'Max':<8}")
    print("-" * 70)
    
    for param, unit in hematologic_params.items():
        if param in df.columns:
            data = df[param].dropna()
            if len(data) > 0:
                mean_val = data.mean()
                min_val = data.min()
                max_val = data.max()
                print(f"{param:<8} {unit:<35} {mean_val:<10.2f} {min_val:<8.2f} {max_val:<8.2f}")
    
    print("-" * 70)
    print()
    
    # Análisis demográfico
    if 'EDAD' in df.columns:
        edad_data = df['EDAD'].dropna()
        print("👥 DATOS DEMOGRÁFICOS:")
        print(f"   • Edad promedio: {edad_data.mean():.1f} años")
        print(f"   • Rango de edad: {edad_data.min():.0f} - {edad_data.max():.0f} años")
        print(f"   • Mediana de edad: {edad_data.median():.1f} años")
        print()
    
    print("🔍 CORRELACIONES MÁS SIGNIFICATIVAS:")
    corr_data = df[list(hematologic_params.keys())].corr()
    
    # Obtener correlaciones más fuertes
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
    
    # Mostrar top 5
    for i, (param1, param2, abs_corr, corr) in enumerate(corr_pairs[:5]):
        direction = "+" if corr > 0 else "-"
        print(f"   {i+1}. {param1} vs {param2}: {corr:.3f} ({direction})")
    
    print()
    print("🚀 PARA USAR LA APLICACIÓN:")
    print("   • Aplicación web: streamlit run app.py")
    print("   • Reporte HTML: python generate_report.py")
    print("   • Instalador automático: instalar_y_ejecutar.bat")
    print()
    print("✅ ¡Análisis completado!")

if __name__ == "__main__":
    mostrar_resumen_datos()