import random
from .entidades import Entidad

class Enemigo(Entidad):
    def __init__(self, x, y, velocidad=2, tamano=30, imagen_path="/static/juego2d/sprites/Enemigo.png", W=1000, H=700):
        super().__init__(x=x, y=y, tamano=tamano, velocidad=velocidad, imagen_path=imagen_path)
        self.color = (0,0,255)
        self.patience = 0
        self.alt_dir = None
        self.alt_steps = 0
        self.W = W
        self.H = H
        self.tipo_movimiento = 'perseguidor'
        self.direccion_patrulla_h = 1
        self.direccion_patrulla_v = 1
        # son atributos para un sistema de daño al jugador
        self.dano = 20  
        self.cooldown_dano = 0  
        self.cooldown_max = 1.0  # no funiona aún

    def _colisiona_rect_paredes(self, nx, ny, paredes):
        min_x, max_x = nx, nx + self.tamano
        min_y, max_y = ny, ny + self.tamano
        for pared in paredes:
            if getattr(pared, "esta_rota", False):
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

        attempts = [
            (self.x + dx, self.y),
            (self.x, self.y + dy),
            (self.x + dx, self.y + dy),
            (self.x - dy, self.y + dx),
            (self.x + dy, self.y - dx)
        ]

        moved = False
        for nx, ny in attempts:
            if not self._colisiona_rect_paredes(nx, ny, paredes):
                self.x = nx
                self.y = ny
                moved = True
                self.patience = 0
                break

        if not moved:
            self.patience += 1
            if self.patience > 2:
                dirs = [(-self.velocidad,0),(self.velocidad,0),(0,-self.velocidad),(0,self.velocidad)]
                random.shuffle(dirs)
                for d in dirs:
                    nx = self.x + d[0]
                    ny = self.y + d[1]
                    if not self._colisiona_rect_paredes(nx, ny, paredes):
                        self.alt_dir = d
                        self.alt_steps = random.randint(4, 10)
                        self.x += d[0]
                        self.y += d[1]
                        self.patience = 0
                        break

    def patrullar_horizontal(self, paredes):
        nx = self.x + self.velocidad * self.direccion_patrulla_h
        ny = self.y
        if not self._colisiona_rect_paredes(nx, ny, paredes):
            self.x = nx
        else:
            self.direccion_patrulla_h *= -1

    def patrullar_vertical(self, paredes):
        nx = self.x
        ny = self.y + self.velocidad * self.direccion_patrulla_v
        if not self._colisiona_rect_paredes(nx, ny, paredes):
            self.y = ny
        else:
            self.direccion_patrulla_v *= -1
    """ # metodo para colisiones del certamen1
    def tocar_jugador(self, jugador):
        return (self.x < jugador.x + jugador.lw and
                self.x + self.tamano > jugador.x and
                self.y < jugador.y + jugador.lh and
                self.y + self.tamano > jugador.y)
    """
    # Método con daño 
    def tocar_jugador_con_dano(self, jugador, delta_time):
        colision = (self.x < jugador.x + jugador.lw and
                   self.x + self.tamano > jugador.x and
                   self.y < jugador.y + jugador.lh and
                   self.y + self.tamano > jugador.y)
        if colision and self.cooldown_dano <= 0:
            dano_recibido = jugador.recibir_dano(self.dano)
            if dano_recibido:
                self.cooldown_dano = self.cooldown_max
                return True
            
        if self.cooldown_dano > 0:
            self.cooldown_dano -= delta_time
            if self.cooldown_dano < 0:
                self.cooldown_dano = 0
                
        return False