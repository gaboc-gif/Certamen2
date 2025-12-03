class Proyectil:
    def __init__(self, x, y, dx, dy, speed=8, tamano=8, owner=None):
        self.x = float(x)
        self.y = float(y)
        self.dx = float(dx)
        self.dy = float(dy)
        # normalize direction
        mag = (self.dx**2 + self.dy**2) ** 0.5
        if mag == 0:
            self.dx, self.dy = 1.0, 0.0
        else:
            self.dx /= mag
            self.dy /= mag
        self.speed = speed
        self.tamano = tamano
        self.owner = owner
        self.activo = True

    def mover(self):
        self.x += self.dx * self.speed
        self.y += self.dy * self.speed

    def rect(self):
        return int(self.x), int(self.y), self.tamano, self.tamano

# en la version del certamen 1, en opencv local el proyectil funciona, no pude adaptarlo al proyecto django actual sin embargo
# como utilice wrappers para el proyectil legacy, decidi dejar este archivo.