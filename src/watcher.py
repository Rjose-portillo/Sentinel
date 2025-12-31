# ==============================================================================
# ARCHIVO: src/watcher.py
# MISIÓN: Detectar cuándo nace un archivo nuevo y decidir si es importante.
# ==============================================================================

import time
from pathlib import Path
# Importamos la clase base de Watchdog para manejar eventos
from watchdog.events import FileSystemEventHandler

# Importamos nuestros propios módulos
from src.gui import alert_new_file, ask_action
from src.sorter import move_file

class SentinelHandler(FileSystemEventHandler):
    """
    Esta clase es nuestro 'Agente de Vigilancia'.
    Watchdog llamará a sus métodos automáticamente cuando pase algo.
    """
    
    def on_created(self, event):
        """Se ejecuta automáticamente cuando se crea un archivo o carpeta."""
        
        # FILTRO 1: Ignorar carpetas
        # Solo nos interesan los archivos, no si creas una nueva carpeta vacía.
        if event.is_directory:
            return

        file_path = Path(event.src_path)
        
        # FILTRO 2: Archivos temporales de descarga
        # Los navegadores crean archivos .crdownload o .part mientras descargan.
        # No queremos mover un archivo que está a medio descargar.
        if file_path.suffix in ['.tmp', '.crdownload', '.part']:
            return

        # TRUCO TÉCNICO PARA WINDOWS/WSL:
        # Cuando Windows crea un archivo, a veces tarda unos milisegundos en
        # liberar el "candado" de escritura. Si intentamos leerlo al instante, falla.
        # Esperamos 1 segundo para asegurar estabilidad.
        time.sleep(1) 
        
        # Intentamos calcular el tamaño para mostrarlo bonito en la GUI
        try:
            # st_size da bytes. Dividimos entre (1024*1024) para obtener Megabytes.
            size_mb = round(file_path.stat().st_size / (1024 * 1024), 2)
            size_str = f"{size_mb} MB"
        except:
            size_str = "Desconocido"

        # === SECUENCIA DE ACCIÓN ===
        
        # 1. ALERTAR: Mostrar la pantalla roja en la terminal
        alert_new_file(file_path.name, size_str)
        
        # 2. DECIDIR: Mostrar el menú y pausar el programa hasta que el usuario responda
        action = ask_action(file_path.name)
        
        # 3. EJECUTAR: Llamar al 'brazo' (sorter) para mover el archivo
        move_file(file_path, action)
