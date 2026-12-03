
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

# Carpeta que se va a ordenar. Empezamos con una de prueba para no
# tocar tu carpeta de Descargas real.
CARPETA = Path.home() / "Downloads"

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
    """Organiza los archivos y registra los movimientos realizados."""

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
