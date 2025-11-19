@echo off
echo ========================================
echo  Instalador de Analisis Hematologico
echo ========================================
echo.

echo Instalando dependencias...
pip install -r requirements.txt

echo.
echo ========================================
echo Instalacion completada!
echo ========================================
echo.
echo Selecciona una opcion:
echo 1. Ejecutar aplicacion web interactiva
echo 2. Generar reporte HTML estatico
echo 3. Salir
echo.

set /p choice="Ingresa tu opcion (1-3): "

if "%choice%"=="1" (
    echo.
    echo Iniciando aplicacion web...
    echo La aplicacion se abrira en tu navegador automaticamente.
    echo Presiona Ctrl+C para detener la aplicacion.
    echo.
    streamlit run app.py
) else if "%choice%"=="2" (
    echo.
    echo Generando reporte HTML...
    python generate_report.py
    echo.
    echo Reporte generado: reporte_hematologico.html
    echo Abriendo reporte en el navegador...
    start reporte_hematologico.html
) else (
    echo.
    echo Saliendo...
)

pause