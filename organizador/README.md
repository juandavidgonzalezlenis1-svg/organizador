# Organizador de Descargas

Automatización en Python que ordena una carpeta llena de archivos revueltos moviendo cada uno a su subcarpeta correspondiente (`Imagenes`, `Documentos`, `Videos`, `Musica`, `Comprimidos`, `Instaladores` y `Otros`) según su extensión.

## Problema que resuelve

Las carpetas de Descargas acumulan cientos de archivos de distintos tipos sin orden, haciendo que buscar un documento o imagen tome demasiado tiempo. Este script clasifica decenas de archivos en menos de un segundo.

- **Archivos temporales:** El script ignora automáticamente descargas incompletas (`.tmp`, `.crdownload`, `.part`) para no interrumpir archivos en curso.

## Cómo usarlo

Solo necesitas Python 3 instalado (no requiere librerías externas):

```bash
python crear_desorden.py      # Crea una carpeta 'descargas_de_prueba' con 56 archivos revueltos
python organizador.py         # Ordena los archivos en sus respectivas carpetas
```

Si `python` no funciona en tu computador, usa `py`.

## Ejemplo de salida en pantalla

```text
Organizando 'descargas_de_prueba'...

  atardecer.jpg  ->  Imagenes/
  hoja_de_vida_2026.pdf  ->  Documentos/
  setup_vscode.exe  ->  Instaladores/

¡Listo! Organicé 56 archivos en 0.015 segundos.
```

## Equipo de desarrollo

- **Integrante 1 (Líder):** Juan David González
- **Integrante 2:** Alex Cuadrado
- **Integrante 3:** Santiago Acevedo
- **Integrante 4:** Esteban Garcia

Markdown## ¿Qué más automatizaríamos?

- _Juan David González:_ Automatizar el respaldo semanal de proyectos de SENA en Google Drive.
- _Alex Cuadrado:_ Organizar automáticamente las fotos y videos recibidos por WhatsApp por mes y año.
- _Santiago Acevedo:_ Eliminar archivos duplicados de la carpeta de Descargas comparando su peso y contenido.
- _Esteban García:_ Programar una tarea automática en Windows para que el organizador se ejecute todos los viernes a las 6:00 PM.
