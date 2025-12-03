import cv2

class Proyectil:
    def __init__(self, x, y, dx, dy, velocidad=10, tamano=8):
        self.x = float(x)
        self.y = float(y)
        self.dx = int(dx) if dx != 0 else 0
        self.dy = int(dy) if dy != 0 else 0
        if self.dx == 0 and self.dy == 0:
            self.dx = 1
        self.velocidad = velocidad
        self.tamano = tamano

    def mover(self):
        self.x += self.dx * self.velocidad
        self.y += self.dy * self.velocidad

    def dibujar(self, img):
        x1 = int(self.x - self.tamano//2)
        y1 = int(self.y - self.tamano//2)
        x2 = x1 + self.tamano
        y2 = y1 + self.tamano
        h, w = img.shape[:2]
        if x2 < 0 or x1 >= w or y2 < 0 or y1 >= h:
            return
        cv2.rectangle(img, (x1,y1), (x2,y2), (255, 255, 0), -1)