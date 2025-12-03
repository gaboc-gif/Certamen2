from EntidadesJuego import EntidadJuego
import numpy as np

class Jugador(EntidadJuego):
    def __init__(self, W, H):
        super().__init__(x=80, y=100, W=W, H=H, tamano=50, velocidad=5, color=(0, 0, 255))
        self.poder = False
        self.tiempo_poder = 0
        self.duracion_poder = 0
        self._last_vx = 1 
        self._last_vy = 0 

    def cargar_imagen(self, ruta):
        return super().cargar_imagen(ruta)

    def actualizar_posicion(self, key):
        vx, vy = 0, 0
        if key == ord('w'): vy = -self.velocidad
        elif key == ord('s'): vy = self.velocidad
        elif key == ord('a'): vx = -self.velocidad
        elif key == ord('d'): vx = self.velocidad

        if key in [ord('w'), ord('s')]:
            vx = 0
        elif key in [ord('a'), ord('d')]:
            vy = 0

        if vx != 0 or vy != 0:
            self._last_vx = int(np.sign(vx))
            self._last_vy = int(np.sign(vy))

        return vx, vy

    def direccion_disparo(self):
        return self._last_vx, self._last_vy