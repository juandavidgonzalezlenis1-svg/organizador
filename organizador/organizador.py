
"""
ORGANIZADOR DE DESCARGAS
========================
Organiza archivos según su extensión y los mueve
a una carpeta correspondiente a su categoría.
"""

from pathlib import Path
import shutil
import time

# Carpeta que se va a organizar
CARPETA = Path("descargas_de_prueba")

# Categorías y extensiones de los archivos
CATEGORIAS = {
    "Imagenes": [".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg"],
    "Documentos": [".pdf", ".docx", ".xlsx", ".pptx", ".txt", ".csv"],
    "Videos": [".mp4", ".mov", ".avi", ".mkv"],
    "Musica": [".mp3", ".wav", ".m4a"],
    "Comprimidos": [".zip", ".rar", ".7z"],
}


def categoria_de(archivo):
    """Devuelve la categoría correspondiente al archivo."""

    extension = archivo.suffix.lower()

    if not extension:
        return "Otros"

    for categoria, extensiones in CATEGORIAS.items():
        if extension in extensiones:
            return categoria

    return "Otros"


def organizar(carpeta):
    """Organiza los archivos dentro de sus respectivas carpetas."""

    if not carpeta.exists():
        print(f"No encontré la carpeta '{carpeta}'.")
        return

    inicio = time.time()
    movidos = 0

    for archivo in carpeta.iterdir():
        if archivo.is_file():
            categoria = categoria_de(archivo)

            destino = carpeta / categoria
            destino.mkdir(exist_ok=True)

            shutil.move(str(archivo), str(destino / archivo.name))

            print(f"  {archivo.name} -> {categoria}/")
            movidos += 1

    segundos = time.time() - inicio

    print(f"\n¡Listo! Organicé {movidos} archivos en {segundos:.3f} segundos.")


if __name__ == "__main__":
    print(f"Organizando '{CARPETA}'...\n")
    organizar(CARPETA)
