#Define las rutas del sistema
import os
from pathlib import Path
#Path: forma moderna de manejar rutas en python
#Funciona tanto en Windows, linux, mac, evitando errores de barras (\ vs /)
# === CONFIGURACIÓN DE RUTAS (MSI-ZERO) ===

#Detecta la carpeta de usuario automaticamente
HOME = Path.home()

# 1. ZONAS DE VIGILANCIA (Entrada)
# Usamos el symlink 'win/down' que creamos anteriormente
DOWNLOADS_DIR = HOME / "win/down"

# 2. ZONAS DE ATERRIZAJE (Salida Linux)
DOCS_LINUX = HOME / "Documentos"
PROYECTOS_DIR = HOME / "Proyectos"

# 3. ZONAS DE ATERRIZAJE (Salida Windows)
DESKTOP_WIN = HOME / "win/desk"

# 4. MAPA DE EXTENSIONES
EXTENSION_MAP = {
    ".pdf": "Documentos",
    ".docx": "Documentos",
    ".jpg": "Imágenes",
    ".png": "Imágenes",
    ".py": "Proyectos",
    ".zip": "Instaladores",
    ".exe": "Instaladores"
}

def check_dirs():
    """Valida que los portales a Windows estén activos."""
    if not DOWNLOADS_DIR.exists():
        raise FileNotFoundError(f"❌ Error Crítico: No se detecta el portal {DOWNLOADS_DIR}")
    return True
