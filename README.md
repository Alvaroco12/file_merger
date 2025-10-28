# 🧰 Unir Archivos — Utilidad en Python

Esta es una pequeña utilidad en **Python** que permite **unir varios archivos de texto o código en un único archivo**.  
La uso principalmente para copiar fácilmente proyectos completos a ChatGPT sin tener que pegar archivo por archivo.

---

## 🚀 Características

- 📝 Une múltiples archivos en el orden que tú definas.  
- 🕒 Genera automáticamente un nombre de archivo con fecha y hora.  
- 📂 Guarda el resultado en la misma carpeta de origen.  
- ⚠️ Si un archivo no existe, muestra un aviso y continúa.  
- 🪟 Compatible con **Windows** y 🍎 **macOS**.

---

## 🧭 Ejemplo de uso

1. Edita las variables en la parte superior del script:
   ```python
   CARPETA = r"C:\Users\Alvaro\Desktop\MiProyecto"
   ARCHIVOS = [
       "main.py",
       "clases/db.py",
       "clases/gestor.py",
       "config.py",
       "README.md"
   ]
   ```
2. Ejecuta el script:
   ```bash
   python unir_archivos_automatico.py
   ```
   *(o doble clic si tienes Python configurado en Windows)*

3. Se generará un archivo en esa misma carpeta, por ejemplo:
   ```
   unido_2025-10-28_17-50-00.txt
   ```

---

## 🧰 Requisitos

- Python 3.7 o superior
- No requiere librerías externas
- No es necesario crear entorno virtual (`venv`) ni `requirements.txt`

---

## 📝 Licencia

Este proyecto es de uso personal pero puedes usarlo libremente.  
Licencia: **MIT**.

---

## ✨ Autor

Creado por **Álvaro Costa**  
📅 Octubre 2025
