
"""
ORGANIZADOR DE DESCARGAS
========================
Organiza archivos según su extensión y los mueve
a una carpeta correspondiente a su categoría.
"""

from pathlib import Path
import shutil
import time

# Carpeta que se va a ordenar. Empezamos con una de prueba para no
# tocar tu carpeta de Descargas real.
CARPETA = Path.home() / "Downloads"

# Categorías y extensiones de los archivos
CATEGORIAS = {
    "Imagenes": [".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg"],
    "Documentos": [".pdf", ".docx", ".xlsx", ".pptx", ".txt", ".csv"],
    "Videos": [".mp4", ".mov", ".avi", ".mkv"],
    "Musica": [".mp3", ".wav", ".m4a"],
    "Comprimidos": [".zip", ".rar", ".7z"],
    }
EXTENSIONES_IGNORADAS = [".tmp", ".crdownload", ".part"]

def categoria_de(archivo):
    """Devuelve la categoría correspondiente al archivo."""

    extension = archivo.suffix.lower()

    if not extension:
        return "Otros"

    for categoria, extensiones in CATEGORIAS.items():
        if extension in extensiones:
            return categoria

    return "Otros"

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
    """Organiza los archivos dentro de sus respectivas carpetas."""

    if not carpeta.exists():
        print(f"No encontré la carpeta '{carpeta}'.")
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

            print(f"  {archivo.name} -> {categoria}/")
            movidos += 1

    segundos = time.time() - inicio

    print(f"\n¡Listo! Organicé {movidos} archivos en {segundos:.3f} segundos.")


if __name__ == "__main__":
    print(f"Organizando '{CARPETA}'...\n")
    organizar(CARPETA)
