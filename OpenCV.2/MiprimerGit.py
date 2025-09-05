import cv2
import numpy as np

# --- Paso 1: Cargar imagen ---
img = cv2.imread(r"C:\Users\Estudiante\Desktop\messi.png")

if img is None:
    print("Error: no se pudo cargar la imagen.")
    exit()

img = cv2.resize(img, (400, 300))

# --- Paso 2: Agregar ruido artificial (sal y pimienta) ---
def agregar_ruido_salpimienta(imagen, prob=0.05):
    salida = np.copy(imagen)
    for i in range(imagen.shape[0]):
        for j in range(imagen.shape[1]):
            r = np.random.rand()
            if r < prob:
                salida[i, j] = 0      # negro
            elif r > 1 - prob:
                salida[i, j] = 255    # blanco
    return salida

img_ruido = agregar_ruido_salpimienta(img, prob=0.05)

# --- Paso 3: Aplicar filtros al ruido ---
blur = cv2.blur(img_ruido, (15,15))
gaussian = cv2.GaussianBlur(img_ruido, (15,15), 0)
median = cv2.medianBlur(img_ruido, 15)
bilateral = cv2.bilateralFilter(img_ruido, 15, 150, 150)

# --- Paso 4: Mostrar resultados lado a lado ---
fila1 = np.hstack((img_ruido, blur))
fila2 = np.hstack((gaussian, median))
comparacion = np.vstack((fila1, fila2))

cv2.imshow("Ruido y Filtros", comparacion)
cv2.waitKey(0)
cv2.destroyAllWindows()
