import cv2
import random
import time
import numpy as np
import os

class Objeto:
    def __init__(self, x, y, imagen_path):
        self.x = x
        self.y = y
        self.activo = True
        self.tamano = 30
        self.imagen_path = imagen_path
        self.imagen = self.cargar_imagen()

    def cargar_imagen(self):
        try:
            from .utils import load_image
            img = load_image(self.imagen_path, size=(self.tamano, self.tamano))
            if img is not None:
                return img
        except Exception:
            pass

        # Imagen por defecto (estrella amarilla)
        return np.full((self.tamano, self.tamano, 3), (0, 255, 255), dtype=np.uint8)

    def dibujar(self, img):
        if self.activo:
            # Centrar el objeto en sus coordenadas
            x1 = self.x - self.tamano // 2
            y1 = self.y - self.tamano // 2
            x2 = x1 + self.tamano
            y2 = y1 + self.tamano
            
            # Verificar límites de la imagen
            if (0 <= x1 < img.shape[1] and 0 <= x2 < img.shape[1] and
                0 <= y1 < img.shape[0] and 0 <= y2 < img.shape[0]):
                img[y1:y2, x1:x2] = self.imagen

    def recoger(self, jugador):
        if not self.activo:
            return False
            
        # Verificar colisión con jugador
        jugador_centro_x = jugador.x + jugador.lw // 2
        jugador_centro_y = jugador.y + jugador.lh // 2
        
        distancia = ((jugador_centro_x - self.x) ** 2 + 
                    (jugador_centro_y - self.y) ** 2) ** 0.5
        
        if distancia < (self.tamano + max(jugador.lw, jugador.lh)) // 2:
            self.activo = False
            jugador.poder = True
            jugador.tiempo_poder = time.time()
            jugador.duracion_poder = random.uniform(3, 7)  # Duración aleatoria
            return True
            
        return False