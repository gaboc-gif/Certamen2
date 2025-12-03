import cv2
import numpy as np
import os

class EntidadJuego:
    def __init__(self, x, y, W, H, tamano=30, velocidad=5, ruta_imagen=None, color=(0, 0, 0)):
        self.x = float(x)
        self.y = float(y)
        self.W = W
        self.H = H
        self.tamano = tamano
        # tamaño visual y de colisión 
        self.ancho = tamano
        self.alto = tamano
        self.lw = int(self.ancho)
        self.lh = int(self.alto)
        self.w = int(self.ancho)
        self.h = int(self.alto)
        self.velocidad = velocidad
        self.color = color
        self.ruta_imagen = ruta_imagen
        self.imagen = None
        if ruta_imagen:
            self.cargar_imagen(ruta_imagen)

    def cargar_imagen(self, ruta):
        try:
            from .utils import load_image
            img = load_image(ruta, size=(self.tamano, self.tamano))
        except Exception:
            img = None

        if img is not None:
            self.imagen = img
            return self.imagen
        try:
            self.imagen = np.full((int(self.alto), int(self.ancho), 3), self.color, dtype=np.uint8)
        except Exception:
            self.imagen = np.zeros((int(self.alto), int(self.ancho), 3), dtype=np.uint8)

        return self.imagen

    def dibujar(self, img):
        if self.imagen is not None:
            x1 = int(self.x)
            y1 = int(self.y)
            x2 = x1 + self.ancho
            y2 = y1 + self.alto
            h, w = img.shape[:2]
            x1c = max(0, x1); y1c = max(0, y1)
            x2c = min(w, x2); y2c = min(h, y2)
            if x2c <= x1c or y2c <= y1c:
                return
            sx = x1c - x1
            sy = y1c - y1
            ex = sx + (x2c - x1c)
            ey = sy + (y2c - y1c)
            try:
                img[y1c:y2c, x1c:x2c] = self.imagen[sy:ey, sx:ex]
            except Exception:
                cv2.rectangle(img, (x1c, y1c), (x2c, y2c), self.color, -1)
        else:
            cv2.rectangle(
                img,
                (int(self.x), int(self.y)),
                (int(self.x + self.ancho), int(self.y + self.alto)),
                self.color,
                -1
            )