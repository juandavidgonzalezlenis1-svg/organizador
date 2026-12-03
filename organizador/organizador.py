
"""
ORGANIZADOR DE DESCARGAS
========================
Organiza archivos según su extensión, muestra un resumen
estadístico y guarda un registro de los movimientos.
"""

from pathlib import Path
import shutil
import time
from datetime import datetime

# Carpeta que se va a organizar
CARPETA = Path("descargas_de_prueba")

# Archivo donde se guardarán los movimientos
REGISTRO = "registro_organizacion.txt"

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
    """Organiza los archivos y registra los movimientos realizados."""

    if not carpeta.exists():
        print(f"No encontré la carpeta '{carpeta}'.")
        return

    inicio = time.time()
    movidos = 0

    # Contadores para cada categoría
    contadores = {categoria: 0 for categoria in CATEGORIAS}
    contadores["Otros"] = 0

    # Lista para guardar los movimientos
    movimientos = []

    for archivo in carpeta.iterdir():

        if archivo.is_file():

            # Evita mover el archivo de registro
            if archivo.name == REGISTRO:
                continue

            categoria = categoria_de(archivo)

            destino = carpeta / categoria
            destino.mkdir(exist_ok=True)

            shutil.move(str(archivo), str(destino / archivo.name))

            print(f"  {archivo.name} -> {categoria}/")

            contadores[categoria] += 1
            movidos += 1

            movimientos.append(
                f"{archivo.name} -> {categoria}/"
            )

    segundos = time.time() - inicio

    # Mostrar resumen estadístico
    print("\n===== RESUMEN DE ORGANIZACIÓN =====")

    for categoria, cantidad in contadores.items():
        print(f"{categoria}: {cantidad} archivos")

    print(f"TOTAL: {movidos} archivos")
    print(f"Tiempo de ejecución: {segundos:.3f} segundos")

    # Guardar fecha, hora y movimientos en el registro
    ruta_registro = carpeta / REGISTRO

    with open(ruta_registro, "a", encoding="utf-8") as registro:
        fecha_hora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

        registro.write(f"\nFecha y hora: {fecha_hora}\n")

        if movimientos:
            for movimiento in movimientos:
                registro.write(movimiento + "\n")
        else:
            registro.write("No se realizaron movimientos.\n")

        registro.write("-" * 40 + "\n")

    print(f"\nRegistro actualizado: {REGISTRO}")


if __name__ == "__main__":
    print(f"Organizando '{CARPETA}'...\n")
    organizar(CARPETA)
