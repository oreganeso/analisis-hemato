# 🩸 Análisis de Valores Hematológicos

Aplicación web interactiva para el análisis estadístico de valores hematológicos desarrollada para investigación de tesis.

## 📋 Características

- **Análisis Estadístico Completo**: Estadísticas descriptivas de todos los parámetros hematológicos
- **Visualizaciones Interactivas**: Gráficos dinámicos con Plotly
- **Análisis de Correlaciones**: Matriz de correlación entre parámetros
- **Distribuciones**: Histogramas y análisis de normalidad
- **Datos Demográficos**: Análisis por edad y contextura física
- **Interfaz Intuitiva**: Navegación fácil por secciones

## 🔬 Parámetros Analizados

- **WBC**: Leucocitos (10³/μL)
- **LYM**: Linfocitos (10³/μL)
- **MID**: Células Intermedias (10³/μL)
- **GRAN**: Granulocitos (10³/μL)
- **RBC**: Eritrocitos (10⁶/μL)
- **HGB**: Hemoglobina (g/dL)
- **HCT**: Hematocrito (%)
- **MCV**: Volumen Corpuscular Medio (fL)
- **MCH**: Hemoglobina Corpuscular Media (pg)
- **MCHC**: Concentración de Hemoglobina Corpuscular Media (g/dL)
- **RDW**: Amplitud de Distribución Eritrocitaria (%)
- **PLT**: Plaquetas (10³/μL)
- **%L**: Porcentaje de Linfocitos (%)
- **%M**: Porcentaje de Monocitos (%)
- **%G**: Porcentaje de Granulocitos (%)

## 🚀 Instalación y Uso

### Opción 1: Aplicación Web Interactiva (Streamlit)

1. **Instalar dependencias**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Ejecutar la aplicación**:
   ```bash
   streamlit run app.py
   ```

3. **Abrir en el navegador**:
   La aplicación se abrirá automáticamente en `http://localhost:8501`

### Opción 2: Reporte HTML Estático

1. **Instalar dependencias**:
   ```bash
   pip install pandas numpy plotly scipy openpyxl
   ```

2. **Generar reporte**:
   ```bash
   python generate_report.py
   ```

3. **Abrir reporte**:
   Se generará el archivo `reporte_hematologico.html` que puedes abrir en cualquier navegador.

## 📊 Secciones de la Aplicación

### 1. Resumen General
- Métricas del dataset
- Estadísticas descriptivas
- Gráfico de valores promedio

### 2. Análisis Individual
- Estadísticas detalladas por parámetro
- Histogramas de distribución
- Box plots

### 3. Correlaciones
- Matriz de correlación interactiva
- Top correlaciones más significativas

### 4. Distribuciones
- Comparación de múltiples parámetros
- Test de normalidad (Shapiro-Wilk)

### 5. Datos Demográficos
- Análisis por edad
- Distribución por contextura física

## 📁 Estructura del Proyecto

```
├── DATAVALUEHEMATOEDIT.xlsx    # Dataset original
├── app.py                      # Aplicación Streamlit
├── generate_report.py          # Generador de reporte HTML
├── requirements.txt            # Dependencias
├── README.md                   # Este archivo
└── reporte_hematologico.html   # Reporte generado (después de ejecutar)
```

## 🔧 Requisitos del Sistema

- Python 3.7 o superior
- Navegador web moderno
- 4GB RAM mínimo recomendado

## 📈 Funcionalidades Técnicas

- **Limpieza automática de datos**: Convierte valores de texto a numéricos
- **Manejo de valores faltantes**: Estadísticas robustas con datos incompletos
- **Visualizaciones responsivas**: Gráficos que se adaptan al tamaño de pantalla
- **Análisis estadístico avanzado**: Tests de normalidad y correlaciones
- **Exportación**: Posibilidad de generar reportes estáticos

## 🎯 Casos de Uso

- Análisis exploratorio de datos hematológicos
- Identificación de patrones y correlaciones
- Generación de reportes para investigación
- Visualización de resultados para presentaciones
- Control de calidad de datos de laboratorio

## 📝 Notas Importantes

- El dataset debe estar en formato Excel (.xlsx)
- Los valores numéricos se limpian automáticamente
- Se manejan diferentes formatos de números (comas, puntos)
- La aplicación es compatible con datos faltantes

## 🤝 Contribuciones

Este proyecto fue desarrollado específicamente para análisis de investigación de tesis. Las mejoras y sugerencias son bienvenidas.

## 📄 Licencia

Proyecto académico para investigación de tesis.