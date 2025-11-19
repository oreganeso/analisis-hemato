"""
Archivo principal para despliegue en Vercel
Este archivo adapta la aplicación Streamlit para funcionar en Vercel
"""

import os
import sys
from pathlib import Path

# Agregar el directorio actual al path
current_dir = Path(__file__).parent
sys.path.insert(0, str(current_dir))

# Configurar variables de entorno para Streamlit
os.environ['STREAMLIT_SERVER_PORT'] = '8000'
os.environ['STREAMLIT_SERVER_ADDRESS'] = '0.0.0.0'
os.environ['STREAMLIT_SERVER_HEADLESS'] = 'true'
os.environ['STREAMLIT_BROWSER_GATHER_USAGE_STATS'] = 'false'

def handler(request):
    """Handler principal para Vercel"""
    import subprocess
    import threading
    import time
    from http.server import HTTPServer, SimpleHTTPRequestHandler
    
    # Ejecutar Streamlit en un hilo separado
    def run_streamlit():
        subprocess.run([
            sys.executable, '-m', 'streamlit', 'run', 'app.py',
            '--server.port=8000',
            '--server.address=0.0.0.0',
            '--server.headless=true',
            '--browser.gatherUsageStats=false'
        ])
    
    # Iniciar Streamlit
    streamlit_thread = threading.Thread(target=run_streamlit)
    streamlit_thread.daemon = True
    streamlit_thread.start()
    
    # Esperar un momento para que Streamlit se inicie
    time.sleep(2)
    
    # Redirigir a Streamlit
    return {
        'statusCode': 302,
        'headers': {
            'Location': 'http://localhost:8000'
        }
    }

# Para desarrollo local
if __name__ == "__main__":
    import streamlit.web.cli as stcli
    import sys
    
    sys.argv = ["streamlit", "run", "app.py"]
    sys.exit(stcli.main())