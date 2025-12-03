class Pared:
    def __init__(self, x, y, ancho, alto, esta_rota=False):
        self.x = int(x)
        self.y = int(y)
        self.ancho = int(ancho)
        self.largo = int(alto)
        self.min_x = self.x
        self.max_x = self.x + self.ancho
        self.min_y = self.y
        self.max_y = self.y + self.largo
        self.esta_rota = esta_rota

    def actualizar_bounds(self):
        self.min_x = self.x
        self.max_x = self.x + self.ancho
        self.min_y = self.y
        self.max_y = self.y + self.largo

    def colisiona_rect(self, rx, ry, rw, rh):
        A_x1, A_y1 = self.min_x, self.min_y
        A_x2, A_y2 = self.max_x, self.max_y
        B_x1, B_y1 = rx, ry
        B_x2, B_y2 = rx + rw, ry + rh
        overlap_x = (A_x1 < B_x2) and (A_x2 > B_x1)
        overlap_y = (A_y1 < B_y2) and (A_y2 > B_y1)
        return overlap_x and overlap_y

    def colisiona(self, entidad):
        return self.colisiona_rect(entidad.x, entidad.y, entidad.ancho, entidad.alto)
