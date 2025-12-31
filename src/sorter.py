# ==============================================================================
# ARCHIVO: src/sorter.py
# MISIÓN: Ejecutar el movimiento físico de archivos en el disco duro.
# ==============================================================================

import shutil  # Librería estándar para operaciones de archivos de alto nivel (mover, copiar)
import os      # Para interactuar con el sistema operativo (ej. borrar archivos)
from pathlib import Path
from rich.console import Console

# Importamos las constantes de rutas desde nuestro archivo de configuración
from src.config import DOCS_LINUX, DESKTOP_WIN, PROYECTOS_DIR

console = Console()

def move_file(file_path: Path, destination_key: str):
    """
    Recibe la ruta del archivo original y la opción elegida por el usuario (1-5).
    Mueve el archivo al destino correspondiente.
    """
    try:
        # CASO 4: BORRAR
        # Si el usuario eligió borrar, eliminamos el archivo y terminamos la función.
        if destination_key == "4": 
            os.remove(file_path)
            console.print(f"[bold red]🗑️  Archivo eliminado: {file_path.name}[/bold red]")
            return

        # DICCIONARIO DE MAPEO
        # Traduce el número ingresado ("1") a la Ruta Real (objeto Path).
        dest_map = {
            "1": DOCS_LINUX,
            "2": DESKTOP_WIN,
            "3": PROYECTOS_DIR
        }

        # .get() busca la clave. Si no existe (ej. opción "5"), devuelve None.
        target_folder = dest_map.get(destination_key)
        
        # Si es None (Ignorar), salimos sin hacer nada.
        if not target_folder:
            console.print("[yellow]⏭️  Operación cancelada (Ignorar)[/yellow]")
            return

        # PASO CRUCIAL: Crear la carpeta destino si no existe.
        # parents=True crea carpetas intermedias (ej. si falta 'Proyectos/2024', la crea).
        # exist_ok=True evita que el programa falle si la carpeta ya existe.
        target_folder.mkdir(parents=True, exist_ok=True)
        
        # Construimos la ruta final: Carpeta Destino + Nombre del Archivo Original
        destination = target_folder / file_path.name
        
        # MOVIMIENTO FÍSICO
        # Usamos shutil.move() en lugar de os.rename() porque shutil es capaz de
        # mover archivos entre discos diferentes (de C: de Windows a Home de Linux).
        # Convertimos a str() por compatibilidad total.
        shutil.move(str(file_path), str(destination))
        
        console.print(f"[bold green]✅ Movido exitosamente a:[/bold green] {target_folder}")

    except Exception as e:
        # Manejo de errores: Si el archivo está abierto en Word, fallará.
        # Capturamos el error para imprimirlo en rojo y que el programa NO se cierre.
        console.print(f"[bold red]❌ Error moviendo archivo:[/bold red] {e}")
