# ==============================================================================
# ARCHIVO: src/gui.py
# MISIÓN: Manejar toda la interfaz visual (TUI - Terminal User Interface).
# ==============================================================================

# Importamos los componentes visuales de la librería 'rich'
from rich.console import Console  # El lienzo donde pintamos
from rich.panel import Panel      # Para crear cajas con bordes
from rich.prompt import Prompt    # Para pedir input al usuario de forma bonita
from rich.table import Table      # Para alinear texto en columnas
from rich import box              # Estilos de bordes (redondeados, dobles, etc.)

# Instanciamos la consola. Es el objeto que controla la salida estándar.
console = Console()

def show_banner():
    """Limpia la pantalla y muestra el encabezado del sistema."""
    console.clear()
    
    # Panel.fit ajusta el ancho de la caja al contenido del texto.
    # Usamos tags como [bold cyan] para dar formato estilo HTML.
    console.print(Panel.fit(
        "[bold cyan]🛡️  SENTINEL FILE WATCHER[/bold cyan]\n[dim]MSI-Zero Architecture[/dim]",
        border_style="cyan",
        box=box.ROUNDED  # Bordes redondeados modernos
    ))

def alert_new_file(filename, filesize):
    """
    Muestra una alerta roja cuando el vigilante detecta algo.
    Recibe el nombre del archivo y su tamaño ya formateado.
    """
    console.print("\n")
    # .rule crea una línea horizontal separadora con texto en medio
    console.rule("[bold red]🚨 OBJETO DETECTADO[/bold red]")
    
    # Usamos una Tabla invisible (sin cabecera) para alinear la información.
    # Es mejor que usar tabuladores (\t) que se pueden romper.
    table = Table(show_header=False, box=box.SIMPLE)
    table.add_row("📄 Archivo:", f"[bold yellow]{filename}[/bold yellow]")
    table.add_row("💾 Tamaño:", f"{filesize}")
    
    console.print(table)

def ask_action(filename):
    """
    Muestra el menú de decisiones y detiene el programa esperando respuesta.
    Retorna: El número (como string "1", "2", etc.) que eligió el usuario.
    """
    # Lista de opciones formateada
    options = [
        "[1] 📂 Mover a Linux (Documentos)",
        "[2] 💻 Mover a Windows (Escritorio)",
        "[3] 🐍 Mover a Proyectos",
        "[4] 🗑️  Borrar Archivo",
        "[5] ⏭️  Ignorar"
    ]
    
    # Envolvemos las opciones en un panel verde para que resalte
    panel = Panel(
        "\n".join(options),
        title=f"Acciones para: {filename}",
        border_style="green"
    )
    console.print(panel)
    
    # Prompt.ask es poderoso: valida automáticamente la respuesta.
    # Si el usuario escribe "9", no lo deja pasar porque no está en 'choices'.
    choice = Prompt.ask(
        "Orden", 
        choices=["1", "2", "3", "4", "5"], 
        default="5"  # Si das Enter sin escribir nada, asume "Ignorar"
    )
    return choice

# Bloque de prueba: Solo corre si ejecutas este archivo directamente (python src/gui.py)
if __name__ == "__main__":
    show_banner()
    alert_new_file("reporte_secreto.pdf", "2.4 MB")
    ask_action("reporte_secreto.pdf")
