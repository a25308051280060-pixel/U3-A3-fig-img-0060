import cv2 
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
# Ambar Fierro NC 0060
print("Ambar Fierro NC 0060")
print("UIII Act3 colocar puntos a una imagen  en blanco y negro ")
# Leer imagen y convertir de BGR a RGB para Matplotlib
mi_imagen = cv2.imread('alaniis yuki.jpeg')
mi_imagen_rgb = cv2.cvtColor(mi_imagen, cv2.COLOR_BGR2RGB)
plt.imshow(mi_imagen_rgb)
plt.title('alanis yuki y Ambar Fierro 0060')
plt.show()
print("+-+-+-+ puntos en la imagen +-+-+-+")
plt.imshow(mi_imagen_rgb)
x_puntos = [100, 100, 300, 340]
y_puntos = [100, 400, 500, 402]
plt.scatter(x_puntos, y_puntos, s=20, c='red')
plt.show()
print("+-+-+-+ cuadros en la imagen +-+-+-+")
img_alanis = cv2.imread('alaniis yuki.jpeg')
img_alanis_rgb = cv2.cvtColor(img_alanis, cv2.COLOR_BGR2RGB)
plt.imshow(img_alanis_rgb)
#x = [100, 220, 220, 100, 100]
#y= [70, 70, 210, 210, 70]
x_cuadro = [100, 220, 220, 100, 100]
y_cuadro = [70, 70, 210, 210, 70]
plt.plot(x_cuadro, y_cuadro, c='blue', linewidth=2)
plt.show()
print("+-+-+-+ circulo verde en la imagen +-+-+-+")
I = cv2.imread('alaniis yuki.jpeg')
plt.imshow(I)
N = 30 # lados del poligono
x_cuadro = np.zeros((N+1,))
y_cuadro = np.zeros((N+1,))
(xc,yc) (340,320)
r = 150 # r4adio
for i in range (N+1):
    t   =2*np.pi/N*I
    x[i] = xc + r*np.cos(t)
    y[i] = yc + r*np.sin(t)
plt.plot(x, y, c='green')
plt.show()