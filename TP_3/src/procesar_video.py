import cv2
import numpy as np
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

def saveFrame(frame, iframe, basename):
    sframe = "{:04d}".format(iframe)
    cv2.imwrite(str(BASE_DIR / f"{basename}.frame.{sframe}.0.png"), frame)
    procFrame(frame, iframe, basename)
    return

def procFrame(frame, iframe, basename):
    grayframe = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    edgesframe = cv2.Canny(grayframe, 50, 150, apertureSize = 3)

    lines = cv2.HoughLinesP( edgesframe, 
                             rho=1, 
                             theta=np.pi/180, 
                             threshold=20, 
                             lines=np.array([]), 
                             minLineLength=0, 
                             maxLineGap=200)
    drawLines(frame, lines)
    if len(basename)>0:
        sframe = "{:04d}".format(iframe)
        cv2.imwrite(str(BASE_DIR / f"{basename}.frame.{sframe}.1.gray.png"), grayframe)
        cv2.imwrite(str(BASE_DIR / f"{basename}.frame.{sframe}.2.edges.png"), edgesframe)
        cv2.imwrite(str(BASE_DIR / f"{basename}.frame.{sframe}.3.lines.png"), frame)
    return

def drawLines(frame, lines):
    for line in lines:
        x1 = line[0]
        y1 = line[1]
        x2 = line[2]
        y2 = line[3]
        cv2.line(frame,(x1,y1),(x2,y2),(0,0,255),2)

    return
# --- Leer un video ------------------------------------------------
cap = cv2.VideoCapture(str(BASE_DIR / f"ruta_1.mp4"))
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))  
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
fps = int(cap.get(cv2.CAP_PROP_FPS))
n_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

#Mecanismo para salvar frames skip es la cantidad de frames a saltear; poner en cero para no grabar ninguno
skip = fps
#skip = 0
basename = "ruta_1"
iframe=0
count=0
while (cap.isOpened()):
    ret, frame = cap.read()
    if ret==True:
        frame = cv2.resize(frame, dsize=(int(width/3), int(height/3)))
        if skip>0:
            if count>0:
                count-=1
            else:
                count=skip
                saveFrame(frame, iframe, basename)
                iframe+=1
        
        cv2.imshow('Frame',frame)
        if cv2.waitKey(25) & 0xFF == ord('q'):
            break
    else:
        break
cap.release()
cv2.destroyAllWindows()
