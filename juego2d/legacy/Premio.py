import cv2
import numpy as np
import os

class Premio:
    def __init__(self, x, y, imagen_path):
        self.x = x
        self.y = y
        self.tamaño = 40
        self.activo = True
        self.imagen_path = imagen_path
        self.imagen = self.cargar_imagen()

    def cargar_imagen(self):
        try:
            from .utils import load_image
            img = load_image(self.imagen_path, size=(self.tamaño, self.tamaño))
            if img is not None:
                return img
        except Exception:
            pass

        return np.full((self.tamaño, self.tamaño, 3), (0, 255, 0), dtype=np.uint8)

    def dibujar(self, img):
        if self.activo:
            x1 = self.x - self.tamaño // 2
            y1 = self.y - self.tamaño // 2
            x2 = x1 + self.tamaño
            y2 = y1 + self.tamaño
            img[y1:y2, x1:x2] = self.imagen

    def recoger(self, jugador):
        if not self.activo:
            return False
        jugador_centro_x = jugador.x + jugador.lw // 2
        jugador_centro_y = jugador.y + jugador.lh // 2
        distancia = ((jugador_centro_x - self.x) ** 2 + (jugador_centro_y - self.y) ** 2) ** 0.5

        if distancia < (self.tamaño + max(jugador.lw, jugador.lh)) // 2:
            self.activo = False
            return True
        return False