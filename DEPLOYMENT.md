# 🚀 Guía de Despliegue - Análisis Hematológico

## 📋 Preparación para GitHub y Vercel

### 1. Subir a GitHub

```bash
# Inicializar repositorio Git (si no existe)
git init

# Agregar todos los archivos
git add .

# Hacer commit inicial
git commit -m "🩸 Aplicación de análisis hematológico completa con Q-Q plots y KDE"

# Conectar con tu repositorio de GitHub (reemplaza con tu URL)
git remote add origin https://github.com/TU_USUARIO/analisis-hematologico.git

# Subir a GitHub
git push -u origin main
```

### 2. Desplegar en Vercel

#### Opción A: Desde la Web de Vercel
1. Ve a [vercel.com](https://vercel.com)
2. Conecta tu cuenta de GitHub
3. Importa el repositorio `analisis-hematologico`
4. Vercel detectará automáticamente la configuración
5. Haz clic en "Deploy"

#### Opción B: Desde la CLI de Vercel
```bash
# Instalar Vercel CLI
npm i -g vercel

# Hacer login
vercel login

# Desplegar
vercel --prod
```

### 3. Configuración Especial para Streamlit

El proyecto incluye:
- `vercel.json`: Configuración de despliegue
- `main.py`: Adaptador para Vercel
- `runtime.txt`: Versión de Python
- `.gitignore`: Archivos a ignorar

### 4. Variables de Entorno (si necesarias)

En Vercel Dashboard > Settings > Environment Variables:
```
STREAMLIT_SERVER_HEADLESS=true
STREAMLIT_BROWSER_GATHER_USAGE_STATS=false
```

### 5. Dominios Personalizados

Una vez desplegado, puedes:
- Usar el dominio automático: `tu-proyecto.vercel.app`
- Configurar un dominio personalizado en Settings > Domains

## 🔧 Solución de Problemas

### Error: "Module not found"
- Verifica que `requirements.txt` esté completo
- Asegúrate de que todos los imports estén correctos

### Error: "Build failed"
- Revisa los logs en Vercel Dashboard
- Verifica que `runtime.txt` tenga la versión correcta de Python

### Error: "Streamlit not loading"
- El despliegue de Streamlit en Vercel puede ser complejo
- Considera usar alternativas como Streamlit Cloud o Heroku

## 🌐 Alternativas de Despliegue

### Streamlit Cloud (Recomendado para Streamlit)
1. Ve a [share.streamlit.io](https://share.streamlit.io)
2. Conecta tu repositorio de GitHub
3. Selecciona `app.py` como archivo principal
4. Despliega automáticamente

### Heroku
```bash
# Crear Procfile
echo "web: streamlit run app.py --server.port=\$PORT --server.address=0.0.0.0" > Procfile

# Desplegar en Heroku
heroku create tu-app-hematologica
git push heroku main
```

## 📊 URLs de Ejemplo

- **Desarrollo Local**: `http://localhost:8501`
- **Vercel**: `https://analisis-hematologico.vercel.app`
- **Streamlit Cloud**: `https://share.streamlit.io/usuario/repo/main/app.py`

## 🔒 Consideraciones de Seguridad

- Los datos están incluidos en el repositorio público
- Para datos sensibles, considera repositorios privados
- Usa variables de entorno para configuraciones sensibles

## 📱 Responsive Design

La aplicación está optimizada para:
- ✅ Desktop
- ✅ Tablet
- ✅ Mobile (con limitaciones en gráficos complejos)

## 🆘 Soporte

Si tienes problemas:
1. Revisa los logs de despliegue
2. Verifica la documentación de Vercel/Streamlit
3. Considera usar Streamlit Cloud como alternativa más simple