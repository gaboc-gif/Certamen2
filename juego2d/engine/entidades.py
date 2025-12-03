import os
try:
    import cv2
except Exception:
    cv2 = None
try:
    import numpy as np
except Exception:
    np = None

class Entidad:
    def __init__(self, x=0, y=0, tamano=30, velocidad=5, color=(0,0,0), imagen_path=None):
        self.x = float(x)
        self.y = float(y)
        self.tamano = tamano
        self.ancho = tamano
        self.alto = tamano
        self.lw = int(self.ancho)
        self.lh = int(self.alto)
        self.w = int(self.ancho)
        self.h = int(self.alto)
        self.velocidad = velocidad
        self.color = color
        self.imagen_path = imagen_path  # ruta URL/relativa para frontend
        self.imagen = None

    def cargar_imagen_local(self, path):
        """
        Método auxiliar si quieres cargar imagen con OpenCV localmente por lo que entendi no es neceario para que funione en 
        el navegador pero lo dejo por si acaso.
        """
        try:
            if cv2 is None:
                return None
            if not os.path.isabs(path):
                base = os.path.dirname(__file__)
                path = os.path.join(base, path)
            img = cv2.imread(path)
            if img is None:
                return None
            img = cv2.resize(img, (self.tamano, self.tamano))
            self.imagen = img
            return img
        except Exception:
            return None
