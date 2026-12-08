import cv2
import numpy as np
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
VIDEOS_DIR = BASE_DIR / "videos"

def region_de_interes(imagen):
    """
    Aplica una máscara para enfocarse en la región de interés (ROI) donde se espera encontrar los carriles.
    Argumentos:
        imagen: Imagen de entrada (proveniente de la imagen de entrada o la cámara).
    Retorna:
        Imagen filtrada con la máscara aplicada, mostrando solo la región de interés para reducir ruido.
    """
    alto, ancho = imagen.shape[:2]
    # Trapecio enfocado en el carril frente al vehículo
    vertices = np.array([[
        (int(ancho * 0.05), alto),
        (int(ancho * 0.45), int(alto * 0.6)),
        (int(ancho * 0.55), int(alto * 0.6)),
        (int(ancho * 0.95), alto),
    ]], dtype=np.int32)

    mascara = np.zeros_like(imagen)
    cv2.fillPoly(mascara, vertices, 255)
    return cv2.bitwise_and(imagen, mascara)


def crear_coordenadas(alto, parametros_linea):
    """
    Crea coordenadas de línea a partir de los parámetros de la línea procesados por HoughLinesP (pendiente e intercepto).
    Argumentos:
        alto: Altura de la imagen.
        parametros_linea: Tupla que contiene la pendiente y el intercepto de la línea.
        Retorna:
            Array con las coordenadas (x1, y1, x2, y2) de la línea.
    """
    pendiente, intercepto = parametros_linea
    y1 = alto
    y2 = int(alto * 0.65)  # Altura máxima donde termina el ROI
    x1 = int((y1 - intercepto) / pendiente)
    x2 = int((y2 - intercepto) / pendiente)
    return np.array([x1, y1, x2, y2])


def promediar_lineas(alto, lineas):
    """
    Promedia las líneas detectadas para obtener una representación más estable de los carriles.
    Argumentos:
        alto: Altura de la imagen.
        lineas: Lista de líneas detectadas por HoughLinesP.
    Retorna:
        Lista de líneas promediadas.
    """
    if lineas is None:
        return []

    ajuste_izquierda = []
    ajuste_derecha = []

    for linea in lineas:
        x1, y1, x2, y2 = linea.reshape(4)
        if x1 == x2:
            continue

        pendiente = (y2 - y1) / (x2 - x1)
        intercepto = y1 - (pendiente * x1)

        # Filtrar ruido y líneas casi horizontales (para evitar lineas horizontales que no representan carriles)
        if abs(pendiente) < 0.5:
            continue

        # Clasificar lineas en izuierda o derecha segun la pendiente.
        # Como la imagen está invertida, las lineas con pendiente negativa corresponden al
        # carril izquierdo y las lineas con pendiente positiva al carril derecho.
        if pendiente < 0:
            ajuste_izquierda.append((pendiente, intercepto))
        else:
            ajuste_derecha.append((pendiente, intercepto))

    lineas_promediadas = []
    if len(ajuste_izquierda) > 0:
        promedio_izq = np.average(ajuste_izquierda, axis=0)
        lineas_promediadas.append(crear_coordenadas(alto, promedio_izq))

    if len(ajuste_derecha) > 0:
        promedio_der = np.average(ajuste_derecha, axis=0)
        lineas_promediadas.append(crear_coordenadas(alto, promedio_der))

    return lineas_promediadas


def dibujar_lineas(imagen, lineas):
    """
    Dibuja las líneas detectadas en la imagen.
    Argumentos:
        imagen: Imagen en la que se dibujarán las líneas.
        lineas: Lista de coordenadas de las líneas a dibujar.
    Retorna:
        Imagen con las líneas dibujadas.
    """
    capa_lineas = np.zeros_like(imagen)
    for x1, y1, x2, y2 in lineas:
        cv2.line(capa_lineas, (x1, y1), (x2, y2), (0, 0, 255), 6)
    return capa_lineas


def procesar_frame(frame):
    """
    Procesa cada frame de video para detectar y dibujar los carriles en la imagen.
    Argumentos:
        frame: Frame de video a procesar.
    Retorna:
        Imagen con los carriles detectados dibujados.
    """
    gris = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    suavizado = cv2.GaussianBlur(gris, (5, 5), 0)
    bordes = cv2.Canny(suavizado, 50, 150)
    bordes_roi = region_de_interes(bordes)

    segmentos = cv2.HoughLinesP(
        bordes_roi,
        rho=2,
        theta=np.pi / 180,
        threshold=50,
        minLineLength=40,
        maxLineGap=130,
    )

    lineas_carril = promediar_lineas(frame.shape[0], segmentos)
    capa_carriles = dibujar_lineas(frame, lineas_carril)

    return cv2.addWeighted(frame, 0.8, capa_carriles, 1.0, 0)


def main():
    # Si cambiamos "./videos/ruta_1.mp4" por "0" podemos ver la cámara web en vivo
    captura = cv2.VideoCapture(str(VIDEOS_DIR / "ruta_1.mp4"))
    width = int(captura.get(cv2.CAP_PROP_FRAME_WIDTH))  
    height = int(captura.get(cv2.CAP_PROP_FRAME_HEIGHT))
    fps = int(captura.get(cv2.CAP_PROP_FPS))


    if not captura.isOpened():
        print("Error: No se pudo abrir el video o la cámara.")
        return
    out = cv2.VideoWriter(str(VIDEOS_DIR / "Video-carriles.mp4"), cv2.VideoWriter_fourcc(*'mp4v'), fps, (width,height))
    while captura.isOpened():
        ret, frame = captura.read()
        if not ret:
            break

        resultado = procesar_frame(frame)
        cv2.imshow("Deteccion de Carriles con OpenCV", resultado)
        out.write(resultado)  # grabo frame --> IMPORTANTE: frame debe tener el mismo tamaño que se definio al crear out.

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    captura.release()
    out.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
