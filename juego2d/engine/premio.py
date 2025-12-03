import math
class Premio:
    def __init__(self, x, y, imagen_path="/static/juego2d/sprites/Premio.png", tamano=40):
        self.x = int(x)
        self.y = int(y)
        self.imagen = imagen_path
        self.tamano = tamano
        self.activo = True

    def recoger(self, jugador):
        if not self.activo:
            return False
        jugador_cx = jugador.x + jugador.lw // 2
        jugador_cy = jugador.y + jugador.lh // 2
        distancia = math.hypot(jugador_cx - self.x, jugador_cy - self.y)
        if distancia < (self.tamano + max(jugador.lw, jugador.lh)) // 2:
            self.activo = False
            return True
        return False
