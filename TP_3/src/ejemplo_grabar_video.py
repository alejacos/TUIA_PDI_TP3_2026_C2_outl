import cv2
import numpy as np

# --- Leer y grabar un video ------------------------------------------------
cap = cv2.VideoCapture('./videos/ruta_1.mp4')
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))  
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
fps = int(cap.get(cv2.CAP_PROP_FPS))

# Trapecio enfocado en el carril frente al vehículo
vertices = np.array([[
    (int(width * 0.05), height),
    (int(width * 0.45), int(height * 0.5)),
    (int(width * 0.55), int(height * 0.5)),
    (int(width * 0.95), height),
]], dtype=np.int32)


out = cv2.VideoWriter('./videos/Video-Output.mp4', cv2.VideoWriter_fourcc(*'mp4v'), fps, (width,height))
while (cap.isOpened()):
    ret, frame = cap.read()
    if ret==True:
        # --- Procesamiento ---------------------------------------------
        #cv2.circle(frame, (int(width/2),int(height/2)), 50, (0,0,255), 10)
        #cv2.fillPoly(frame, vertices, (0, 255, 0))
        # Visualizacion ubicación máscara para procesar Hough
        cv2.polylines(img=frame,
                      pts=vertices,
                      isClosed=True,
                      color=(0, 0, 255), # Color en formato BGR
                      thickness=6
                      )

        # --- Muestro por pantalla ------------
        frame_show = cv2.resize(frame, dsize=(int(width/3), int(height/3)))
        cv2.imshow('Frame',frame_show)
        # ---------------------------------------------------------------
        out.write(frame)  # grabo frame --> IMPORTANTE: frame debe tener el mismo tamaño que se definio al crear out.
        if cv2.waitKey(25) & 0xFF == ord('q'):
            break
    else:
        break

cap.release()
out.release()
cv2.destroyAllWindows()
