@echo off
echo ========================================
echo  Script de Despliegue - Analisis Hematologico
echo ========================================
echo.

echo Verificando Git...
git --version >nul 2>&1
if errorlevel 1 (
    echo Error: Git no esta instalado
    echo Descarga Git desde: https://git-scm.com/
    pause
    exit /b 1
)

echo.
echo Selecciona una opcion:
echo 1. Inicializar repositorio y subir a GitHub
echo 2. Solo hacer commit y push
echo 3. Preparar para Vercel
echo 4. Salir
echo.

set /p choice="Ingresa tu opcion (1-4): "

if "%choice%"=="1" (
    echo.
    set /p repo_url="Ingresa la URL de tu repositorio GitHub: "
    
    echo Inicializando repositorio Git...
    git init
    
    echo Agregando archivos...
    git add .
    
    echo Haciendo commit inicial...
    git commit -m "🩸 Aplicacion de analisis hematologico completa con Q-Q plots y KDE"
    
    echo Conectando con GitHub...
    git remote add origin %repo_url%
    
    echo Subiendo a GitHub...
    git push -u origin main
    
    echo.
    echo ✅ Proyecto subido a GitHub exitosamente!
    echo.
    echo Proximos pasos:
    echo 1. Ve a vercel.com
    echo 2. Conecta tu cuenta de GitHub
    echo 3. Importa el repositorio
    echo 4. Despliega automaticamente
    
) else if "%choice%"=="2" (
    echo.
    set /p commit_msg="Ingresa el mensaje del commit: "
    
    echo Agregando cambios...
    git add .
    
    echo Haciendo commit...
    git commit -m "%commit_msg%"
    
    echo Subiendo cambios...
    git push
    
    echo ✅ Cambios subidos exitosamente!
    
) else if "%choice%"=="3" (
    echo.
    echo Verificando archivos necesarios para Vercel...
    
    if exist "vercel.json" (
        echo ✅ vercel.json encontrado
    ) else (
        echo ❌ vercel.json no encontrado
    )
    
    if exist "requirements.txt" (
        echo ✅ requirements.txt encontrado
    ) else (
        echo ❌ requirements.txt no encontrado
    )
    
    if exist "main.py" (
        echo ✅ main.py encontrado
    ) else (
        echo ❌ main.py no encontrado
    )
    
    echo.
    echo Instalando Vercel CLI...
    npm install -g vercel
    
    echo.
    echo Desplegando en Vercel...
    vercel --prod
    
) else (
    echo Saliendo...
)

echo.
pause