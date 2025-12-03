import cv2
import numpy as np
import os
import random

class Enemigo:
    def __init__(self, x, y, velocidad=2, color=(0,0,255), imagen_path="Enemigo.png", W=1000, H=700):
        self.x = float(x)
        self.y = float(y)
        self.tamano = 30
        self.velocidad = velocidad
        self.color = color
        # tipo_movimiento por defecto
        self.tipo_movimiento = 'perseguidor'
        self.lw, self.lh = self.tamano, self.tamano
        self.imagen_path = imagen_path
        self.imagen = self.cargar_imagen()
        self.patience = 0 
        self.W = W
        self.H = H
        # dirección alternativa cuando está atascado
        self.alt_dir = None
        self.alt_steps = 0

    def cargar_imagen(self):
        try:
            from .utils import load_image
            img = load_image(self.imagen_path, size=(self.tamano, self.tamano))
            return img
        except Exception:
            return None

    def _colisiona_rect_paredes(self, nx, ny, paredes):
        min_x, max_x = nx, nx + self.tamano
        min_y, max_y = ny, ny + self.tamano
        for pared in paredes:
            if pared.esta_rota:
                continue
            if (max_x > pared.min_x and min_x < pared.max_x and
                max_y > pared.min_y and min_y < pared.max_y):
                return True
        if nx < 0 or ny < 0 or (nx + self.tamano) > self.W or (ny + self.tamano) > self.H:
            return True
        return False

    def mover_hacia_jugador(self, jugador, paredes):

        dx = 0
        dy = 0
        if self.x < jugador.x: dx = self.velocidad
        elif self.x > jugador.x: dx = -self.velocidad
        if self.y < jugador.y: dy = self.velocidad
        elif self.y > jugador.y: dy = -self.velocidad

        if self.alt_steps > 0 and self.alt_dir is not None:
            nx = self.x + self.alt_dir[0]
            ny = self.y + self.alt_dir[1]
            if not self._colisiona_rect_paredes(nx, ny, paredes):
                self.x, self.y = nx, ny
                self.alt_steps -= 1
                return
            else:
                self.alt_steps = 0
                self.alt_dir = None
        intentos = [
            (self.x + dx, self.y),       # mover en X
            (self.x, self.y + dy),       # mover en Y
            (self.x + dx, self.y + dy),  # diagonal hacia jugador
            (self.x - dy, self.y + dx),  # desviación perpendicular 1
            (self.x + dy, self.y - dx)   # desviación perpendicular 2
        ]

        moved = False
        for nx, ny in intentos:
            if not self._colisiona_rect_paredes(nx, ny, paredes):
                self.x = nx
                self.y = ny
                moved = True
                self.patience = 0
                break

        if not moved:
            self.patience += 1
            if self.patience > 2:
                # elige dirección alternativa aleatoria (pequeños pasos)
                dirs = [(-self.velocidad,0),(self.velocidad,0),(0,-self.velocidad),(0,self.velocidad)]
                random.shuffle(dirs)
                for d in dirs:
                    nx = self.x + d[0]
                    ny = self.y + d[1]
                    if not self._colisiona_rect_paredes(nx, ny, paredes):
                        self.alt_dir = d
                        self.alt_steps = random.randint(4, 10)
                        # aplica primer paso
                        self.x += d[0]
                        self.y += d[1]
                        self.patience = 0
                        break
            # si aún no puede moverse, se queda en su sitio 

    def patrullar_horizontal(self, paredes):
        if not hasattr(self, 'direccion_patrulla_h'):
            self.direccion_patrulla_h = 1 

        nx = self.x + self.velocidad * self.direccion_patrulla_h
        ny = self.y
        if not self._colisiona_rect_paredes(nx, ny, paredes):
            self.x = nx
            self.y = ny
        else:
            self.direccion_patrulla_h *= -1

    def patrullar_vertical(self, paredes):
        if not hasattr(self, 'direccion_patrulla_v'):
            self.direccion_patrulla_v = 1 
        nx = self.x
        ny = self.y + self.velocidad * self.direccion_patrulla_v

        if not self._colisiona_rect_paredes(nx, ny, paredes):
            self.x = nx
            self.y = ny
        else:
            self.direccion_patrulla_v *= -1

    def dibujar(self, img):
        if self.imagen is not None:
            x1 = int(self.x)
            y1 = int(self.y)
            x2 = x1 + self.tamano
            y2 = y1 + self.tamano
            h, w = img.shape[:2]
            x1_c = max(0, x1); y1_c = max(0, y1)
            x2_c = min(w, x2); y2_c = min(h, y2)
            if x2_c <= x1_c or y2_c <= y1_c:
                return
            start_x = x1_c - x1; start_y = y1_c - y1
            end_x = start_x + (x2_c - x1_c); end_y = start_y + (y2_c - y1_c)
            img[y1_c:y2_c, x1_c:x2_c] = self.imagen[start_y:end_y, start_x:end_x]
        else:
            cv2.rectangle(img, (int(self.x), int(self.y)),
                          (int(self.x + self.tamano), int(self.y + self.tamano)),
                          self.color, -1)

    def tocar_jugador(self, jugador):
        return (self.x < jugador.x + jugador.lw and
                self.x + self.tamano > jugador.x and
                self.y < jugador.y + jugador.lh and
                self.y + self.tamano > jugador.y)