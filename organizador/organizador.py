"""
ORGANIZADOR DE DESCARGAS
========================
Toma una carpeta desordenada y mueve cada archivo a una subcarpeta
según su tipo: Imagenes, Documentos, Videos, Musica, Comprimidos, Otros.

Cómo usarlo:
    1. Crea la carpeta de prueba:   python crear_desorden.py
    2. Ordénala:                    python organizador.py

Solo usa módulos que ya vienen con Python. No hay que instalar nada.
"""

from pathlib import Path   # Para trabajar con carpetas y archivos
import shutil              # Para mover archivos
import time                # Para medir cuánto se demora

# ------------------------------------------------------------------
# CONFIGURACIÓN: cambia estos valores para adaptar el organizador
# ------------------------------------------------------------------

# Carpeta que se va a ordenar. Empezamos con una de prueba para no
# tocar tu carpeta de Descargas real.
CARPETA = Path.home() / "Downloads"

# Cada categoría y las extensiones que le pertenecen
CATEGORIAS = {
    "Imagenes":    [".jpg", ".jpeg", ".png", ".gif", ".webp"],
    "Documentos":  [".pdf", ".docx", ".xlsx", ".pptx", ".txt", ".csv"],
    "Videos":      [".mp4", ".mov", ".avi", ".mkv"],
    "Musica":      [".mp3", ".wav", ".m4a"],
    "Comprimidos": [".zip", ".rar", ".7z"],
    }
EXTENSIONES_IGNORADAS = [".tmp", ".crdownload", ".part"]

def categoria_de(archivo):
    """Devuelve el nombre de la categoría según la extensión del archivo."""
    extension = archivo.suffix.lower()          # ".PDF" -> ".pdf"
    for categoria, extensiones in CATEGORIAS.items():
        if extension in extensiones:
            return categoria
    return "Otros"                              # Si no está en ninguna

def ruta_sin_colision(destino, nombre_archivo):
    """Si el archivo ya existe en destino, devuelve nombre (2).ext, (3).ext, etc."""
    ruta = destino / nombre_archivo
    if not ruta.exists():
        return ruta
    stem = ruta.stem
    suffix = ruta.suffix
    contador = 2
    while True:
        nueva_ruta = destino / f"{stem} ({contador}){suffix}"
        if not nueva_ruta.exists():
            return nueva_ruta
        contador += 1

def organizar(carpeta):
    """Mueve cada archivo de la carpeta a la subcarpeta de su categoría."""
    if not carpeta.exists():
        print(f"No encontré la carpeta '{carpeta}'. ¿Ejecutaste crear_desorden.py?")
        return
        archivos_a_mover = [a for a in carpeta.iterdir() if a.is_file()]
    respuesta = input(
        f"Voy a ordenar {len(archivos_a_mover)} archivos en {carpeta}. ¿Continuar? (s/n): "
    ).strip().lower()
    if respuesta != "s":
        print("Operación cancelada. No se movió ningún archivo.")
        return
    inicio = time.time()                        # Empieza el cronómetro
    movidos = 0                                 # Contador de archivos movidos

    for archivo in carpeta.iterdir():           # Recorre lo que hay adentro
        if archivo.is_file() and archivo.suffix.lower() not in EXTENSIONES_IGNORADAS:                  # Ignora las carpetas
            categoria = categoria_de(archivo)
            destino = carpeta / categoria
            destino.mkdir(exist_ok=True)        # Crea la subcarpeta si no existe
            ruta_final = ruta_sin_colision(destino, archivo.name)
            shutil.move(str(archivo), str(ruta_final))
            print(f"  {archivo.name}  ->  {categoria}/{ruta_final.name}")
            movidos += 1                        # Suma uno al contador

    segundos = time.time() - inicio             # Detiene el cronómetro
    print(f"\n¡Listo! Organicé {movidos} archivos en {segundos:.3f} segundos.")


# Esto se ejecuta cuando corres:  python organizador.py
if __name__ == "__main__":
    print(f"Organizando '{CARPETA}'...\n")
    organizar(CARPETA)
