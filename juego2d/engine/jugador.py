from .entidades import Entidad
import time

def _sign(v):
    if v > 0:
        return 1
    if v < 0:
        return -1
    return 0

class Jugador(Entidad):
    def __init__(self, W=1000, H=700, tamano=50, velocidad=5, imagen_path="/static/juego2d/sprites/Jumpking.png"):
        super().__init__(x=80, y=100, tamano=tamano, velocidad=velocidad, imagen_path=imagen_path)
        self.W = W
        self.H = H
        self.poder = False
        self.tiempo_poder = 0.0
        self.duracion_poder = 5.0
        self._last_vx = 1
        self._last_vy = 0
        
      #sistema de vida y daño del jugador
        self.vida = 100
        self.vida_maxima = 100
        self.invulnerable = False
        self.tiempo_invulnerable = 0
        self.duracion_invulnerabilidad = 1.0  # realmente no funciona aun 

    def mover(self, dx, dy):
        self.x += dx
        self.y += dy
        # clamp a pantalla
        self.x = max(0, min(self.x, self.W - self.ancho))
        self.y = max(0, min(self.y, self.H - self.alto))
        if dx != 0 or dy != 0:
            self._last_vx = int(_sign(dx)) if dx != 0 else self._last_vx
            self._last_vy = int(_sign(dy)) if dy != 0 else self._last_vy

    def direccion_disparo(self):
        return self._last_vx, self._last_vy

    def activar_poder(self, duracion=None):
        self.poder = True
        self.tiempo_poder = time.time()
        if duracion is not None:
            self.duracion_poder = duracion

    def actualizar_poder(self):
        if self.poder:
            restante = self.duracion_poder - (time.time() - self.tiempo_poder)
            if restante <= 0:
                self.poder = False
                return 0.0
            return restante
        return 0.0
    
    def update(self, delta_time):
        """Actualiza estados temporales del jugador en teoria pero no esta funcionando"""
        if self.invulnerable:
            self.tiempo_invulnerable += delta_time
            if self.tiempo_invulnerable >= self.duracion_invulnerabilidad:
                self.invulnerable = False
                self.tiempo_invulnerable = 0
                
        # Actualizar poder
        if self.poder:
            restante = self.duracion_poder - (time.time() - self.tiempo_poder)
            if restante <= 0:
                self.poder = False
                return 0.0
            return restante
        return 0.0
    
    def recibir_dano(self, cantidad):
        if self.invulnerable:
            return False
            
        self.vida -= cantidad
        if self.vida < 0:
            self.vida = 0
            
        # Activar invulnerabilidad
        self.invulnerable = True
        self.tiempo_invulnerable = 0
        
        return True
    
    def curar(self, cantidad):
        self.vida += cantidad
        if self.vida > self.vida_maxima:
            self.vida = self.vida_maxima
    
    def esta_vivo(self):
        return self.vida > 0
    
    def get_vida_porcentaje(self):
        return (self.vida / self.vida_maxima) * 100