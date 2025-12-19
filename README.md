# Extractor de Imágenes PDF Pro

Una aplicación de escritorio moderna y sencilla construida con Python y CustomTkinter para extraer todas las imágenes contenidas en un archivo PDF y guardarlas en una carpeta seleccionada.

## Características

- **Interfaz Moderna:** Utiliza CustomTkinter para una apariencia oscura y limpia.
- **Fácil de usar:** Selecciona el archivo PDF, la carpeta de destino y haz clic en extraer.
- **Barra de Progreso:** Visualiza el avance de la extracción página por página.
- **Multihilo:** La interfaz no se congela durante el proceso de extracción gracias al uso de hilos (threading).
- **Soporte de Formatos:** Extrae imágenes en su formato original (JPEG, PNG, etc.) tal como están incrustadas en el PDF.

## Requisitos

Para ejecutar el script desde el código fuente, necesitas tener Python instalado.

### Entorno Virtual (Recomendado)

Se recomienda crear un entorno virtual para evitar conflictos con otras librerías del sistema:

```bash
python -m venv venv
# Activar en Windows:
.\venv\Scripts\activate
```

### Instalación de dependencias

Abre tu terminal y ejecuta el siguiente comando para instalar las librerías necesarias:

```bash
pip install -r requirements.txt
```

*Nota: `pymupdf` es la librería que permite el uso de `import fitz`.*

## Uso

### Ejecutable (.exe)

La aplicación ya se encuentra compilada en la carpeta `dist`.
1. Abre la carpeta `dist`.
2. Ejecuta el archivo `image_extractor.exe`.

### Desde código fuente

1. Clona este repositorio: `git clone https://github.com/EnriqueKloosterman/extractor_de_imagenes.git`
2. Ejecuta el script principal:

```bash
python image_extractor.py
```

3. En la aplicación:
   - Haz clic en **"Seleccionar PDF"** para elegir el documento.
   - Haz clic en **"Carpeta de Destino"** para elegir dónde guardar las imágenes.
   - Presiona **"Iniciar Extracción"**.

## Tecnologías

- Python
- [CustomTkinter](https://github.com/TomSchimansky/CustomTkinter)
- [PyMuPDF](https://pymupdf.readthedocs.io/en/latest/)
