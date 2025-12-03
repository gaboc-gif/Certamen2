import cv2
class Pared:

    def __init__(self, x1, y1, x2, y2, color=(0, 0, 0), grosor=5):
        self.x1, self.y1 = int(x1), int(y1)
        self.x2, self.y2 = int(x2), int(y2)
        self.color = color
        self.grosor = int(grosor)
        self.esta_rota = False

        self.es_horizontal = abs(self.y1 - self.y2) < 10
        self.es_vertical = abs(self.x1 - self.x2) < 10

        # límites sin ampliar por grosor
        self.min_x = min(self.x1, self.x2)
        self.max_x = max(self.x1, self.x2)
        self.min_y = min(self.y1, self.y2)
        self.max_y = max(self.y1, self.y2)

    def dibujar(self, img):
        if not self.esta_rota:
            cv2.line(img, (self.x1, self.y1), (self.x2, self.y2), self.color, self.grosor)

    def colisiona(self, jugador, vx, vy):
        if self.esta_rota:
            return False

        jugador_izq_new = jugador.x + vx
        jugador_der_new = jugador_izq_new + getattr(jugador, 'ancho', getattr(jugador, 'lw', 0))
        jugador_sup_new = jugador.y + vy
        jugador_inf_new = jugador_sup_new + getattr(jugador, 'alto', getattr(jugador, 'lh', 0))

        # chequeo rápido por bounding box
        if not (jugador_der_new > self.min_x and jugador_izq_new < self.max_x and
                jugador_inf_new > self.min_y and jugador_sup_new < self.max_y):
            return False

        # verificación por orientación de la pared
        if self.es_horizontal:
            y_pared = (self.y1 + self.y2) // 2
            return (jugador_sup_new <= y_pared + self.grosor and
                    jugador_inf_new >= y_pared - self.grosor)
        elif self.es_vertical:
            x_pared = (self.x1 + self.x2) // 2
            return (jugador_izq_new <= x_pared + self.grosor and
                    jugador_der_new >= x_pared - self.grosor)

        return False