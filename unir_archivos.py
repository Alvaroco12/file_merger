import os
from datetime import datetime

# 📁 Ruta de la carpeta donde están los archivos
CARPETA = r"/Users/alvaro/Desktop/MiProyecto"   # ← Cambia esta ruta a la tuya (usa r"..." en Windows)

# 📝 Lista de archivos a unir (en el orden que quieras)
ARCHIVOS = [
    "main.py",
    "clases/db.py",
    "clases/gestor.py",
    "config.py",
    "README.md"
]

# 🕒 Generar nombre del archivo de salida automáticamente con fecha y hora
timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
ARCHIVO_SALIDA = f"unido_{timestamp}.txt"

# 📍 Ruta completa donde se guardará el archivo final
RUTA_SALIDA = os.path.join(CARPETA, ARCHIVO_SALIDA)


def unir_archivos(carpeta, archivos, salida):
    """Une varios archivos en uno solo, agregando separadores con sus nombres."""
    with open(salida, "w", encoding="utf-8") as out:
        for nombre in archivos:
            ruta = os.path.join(carpeta, nombre)
            if os.path.exists(ruta) and os.path.isfile(ruta):
                with open(ruta, "r", encoding="utf-8") as f:
                    contenido = f.read()
                out.write(f"\n\n=== 📄 {nombre} ===\n")
                out.write(contenido)
                print(f"✅ Añadido: {nombre}")
            else:
                print(f"⚠️ No se encontró el archivo: {nombre}")
    print(f"\n✨ Archivo final generado: {os.path.abspath(salida)}")


if __name__ == "__main__":
    if not os.path.isdir(CARPETA):
        print(f"❌ La carpeta no existe: {CARPETA}")
    else:
        unir_archivos(CARPETA, ARCHIVOS, RUTA_SALIDA)
