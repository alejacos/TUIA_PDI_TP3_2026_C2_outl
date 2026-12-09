# UNR | TUIA | PDI

# TRABAJO PRÁCTICO N° 3 - Año 2026 - 2° Semestre

# Detección de carriles

Trabajo práctico de Procesamiento Digital de Imágenes (PDI). El script procesa un video, detecta los bordes de la calzada y dibuja sobre la imagen los carriles estimados.

## Requisitos

- Python 3.11.18
- Las dependencias declaradas en [`requirements.txt`](requirements.txt)

El script utiliza principalmente:

- **OpenCV** (`opencv-python`): lectura y procesamiento del video, detección de bordes y visualización.
- **NumPy** (`numpy`): operaciones con imágenes y cálculo de las líneas.
- **pathlib**: módulo de la biblioteca estándar de Python para manejar rutas.

El archivo `requirements.txt` también incluye dependencias adicionales del entorno. Para instalarlas todas:

```bash
python -m pip install -r requirements.txt
```

| Librería | Paquete de instalación | Versión |
| --- | --- | ---: |
| NumPy | `numpy` | 2.4.6 |
| OpenCV | `opencv-python` | 4.10.0 |


## Ejecución

Desde la carpeta raíz del repositorio, ejecutá:

```bash
python TP_3/TP3_PDI_Deteccion_carril.py
```

El programa toma por defecto el video `TP_3/videos/ruta_1.mp4`. Durante el procesamiento muestra una ventana con el resultado y guarda el video procesado como `TP_3/videos/Video-carriles.mp4`. Presioná **q** para detener la reproducción.

Si reemplazás el video de entrada, conservá el nombre `ruta_1.mp4` y ubicá el archivo en `TP_3/videos/`.

## Informe técnico

En la raíz del repositorio se incluye el informe técnico en PDF.
````