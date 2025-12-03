"""
La idea es mantener la lógica del certamen 1 en legacy(OpenCV) pero permitir que `MotorJuego`
trate a las entidades como si fueran las clases del engine. de esta forma se intenta un puente
entre correr el proyeto django y Opencv. sinceramente no es perfecto pero es funcional y cumple con la integracion del certamen1.
Al proyecto django. 
"""
from typing import Optional


class LegacyJugadorWrapper:
    def __init__(self, W: int, H: int, imagen_path: Optional[str] = None):
        try:
            from juego2d.legacy.Jugador import Jugador as LegacyJugador
        except Exception:
            LegacyJugador = None

        if LegacyJugador is None:
            self._inner = type('MinJugador', (), {})()
            self._inner.x = 80
            self._inner.y = 100
            self._inner.tamano = 50
            self._inner.ancho = 50
            self._inner.alto = 50
            self._inner.lw = 50
            self._inner.lh = 50
            self._inner.velocidad = 5
            self._inner.poder = False
            self._inner._last_vx = 1
            self._inner._last_vy = 0
            self._inner.W = W
            self._inner.H = H
        else:
            self._inner = LegacyJugador(W, H)
        self.imagen_path = imagen_path or getattr(self._inner, 'ruta_imagen', getattr(self._inner, 'imagen_path', None))
    @property
    def x(self):
        return float(self._inner.x)

    @x.setter
    def x(self, v):
        self._inner.x = float(v)

    @property
    def y(self):
        return float(self._inner.y)

    @y.setter
    def y(self, v):
        self._inner.y = float(v)

    @property
    def tamano(self):
        return int(getattr(self._inner, 'tamano', getattr(self._inner, 'ancho', 30)))

    @property
    def ancho(self):
        return int(getattr(self._inner, 'ancho', self.tamano))

    @property
    def alto(self):
        return int(getattr(self._inner, 'alto', self.tamano))

    @property
    def lw(self):
        return int(getattr(self._inner, 'lw', self.ancho))

    @property
    def lh(self):
        return int(getattr(self._inner, 'lh', self.alto))

    @property
    def velocidad(self):
        return int(getattr(self._inner, 'velocidad', 5))
    
    @velocidad.setter
    def velocidad(self, v):
        try:
            self._inner.velocidad = int(v)
        except Exception:
            try:
                setattr(self._inner, 'speed', int(v))
            except Exception:
                pass
    def mover(self, dx, dy):
        try:
            self._inner.x += dx
            self._inner.y += dy
        except Exception:
            self._inner.x = float(getattr(self._inner, 'x', 0) + dx)
            self._inner.y = float(getattr(self._inner, 'y', 0) + dy)
        # clamp
        try:
            self._inner.x = max(0, min(self._inner.x, self._inner.W - self.ancho))
            self._inner.y = max(0, min(self._inner.y, self._inner.H - self.alto))
        except Exception:
            pass
        if dx != 0 or dy != 0:
            try:
                if dx != 0:
                    self._inner._last_vx = 1 if dx > 0 else -1
                if dy != 0:
                    self._inner._last_vy = 1 if dy > 0 else -1
            except Exception:
                pass

    def direccion_disparo(self):
        return (int(getattr(self._inner, '_last_vx', 1)), int(getattr(self._inner, '_last_vy', 0)))

    def activar_poder(self, duracion=None):
        try:
            self._inner.poder = True
            self._inner.tiempo_poder = __import__('time').time()
            if duracion is not None:
                self._inner.duracion_poder = duracion
        except Exception:
            pass

    def actualizar_poder(self):
        try:
            if getattr(self._inner, 'poder', False):
                restante = getattr(self._inner, 'duracion_poder', 0) - (__import__('time').time() - getattr(self._inner, 'tiempo_poder', 0))
                if restante <= 0:
                    self._inner.poder = False
                    return 0.0
                return restante
        except Exception:
            pass
        return 0.0

    def update(self, delta_time):
        """Actualizar estados temporales: invulnerabilidad y poder (compatibilidad)."""
        try:
            if getattr(self._inner, 'invulnerable', False):
                pass
        except Exception:
            pass
        try:
            return self.actualizar_poder()
        except Exception:
            return 0.0
    def __repr__(self):
        return f"LegacyJugadorWrapper(x={self.x},y={self.y})"
    @property
    def poder(self):
        return bool(getattr(self._inner, 'poder', False))

    @poder.setter
    def poder(self, v):
        try:
            self._inner.poder = bool(v)
        except Exception:
            pass

    @property
    def invulnerable(self):
        return bool(getattr(self._inner, 'invulnerable', False))

    @invulnerable.setter
    def invulnerable(self, v):
        try:
            self._inner.invulnerable = bool(v)
        except Exception:
            pass

    @property
    def vida(self):
        return int(getattr(self._inner, 'vida', getattr(self._inner, 'health', 100)))

    @vida.setter
    def vida(self, v):
        try:
            self._inner.vida = int(v)
        except Exception:
            try:
                self._inner.health = int(v)
            except Exception:
                pass

    @property
    def vida_maxima(self):
        return int(getattr(self._inner, 'vida_maxima', getattr(self._inner, 'max_health', 100)))

    @vida_maxima.setter
    def vida_maxima(self, v):
        try:
            self._inner.vida_maxima = int(v)
        except Exception:
            try:
                self._inner.max_health = int(v)
            except Exception:
                pass


class LegacyPremioWrapper:
    def __init__(self, x, y, imagen_path=None):
        try:
            from juego2d.legacy.Premio import Premio as LegacyPremio
        except Exception:
            LegacyPremio = None
        if LegacyPremio is None:
            # minimal fallback
            self._inner = type('MinPremio', (), {})()
            self._inner.x = int(x)
            self._inner.y = int(y)
            self._inner.tamano = 40
            self._inner.imagen_path = imagen_path
            self._inner.activo = True
        else:
            self._inner = LegacyPremio(x, y, imagen_path)

    @property
    def x(self):
        return int(self._inner.x)

    @property
    def y(self):
        return int(self._inner.y)

    @property
    def imagen(self):
        return getattr(self._inner, 'imagen_path', getattr(self._inner, 'imagen', None))

    @property
    def activo(self):
        return bool(getattr(self._inner, 'activo', True))

    def recoger(self, jugador):
        try:
            return self._inner.recoger(jugador)
        except Exception:
            # try emulate engine behavior
            try:
                jugador_cx = jugador.x + jugador.lw // 2
                jugador_cy = jugador.y + jugador.lh // 2
                distancia = ((jugador_cx - self.x) ** 2 + (jugador_cy - self.y) ** 2) ** 0.5
                if distancia < (self._inner.tamano + max(jugador.lw, jugador.lh)) // 2:
                    try:
                        self._inner.activo = False
                    except Exception:
                        pass
                    return True
            except Exception:
                pass
        return False


class LegacyProyectilWrapper:
    def __init__(self, x, y, dx, dy, velocidad=10, tamano=8, owner=None):
        try:
            from juego2d.legacy.Proyectil import Proyectil as LegacyProy
        except Exception:
            LegacyProy = None
        if LegacyProy is None:
            # fallback to engine-like simple object
            self._inner = type('MinProj', (), {})()
            self._inner.x = float(x)
            self._inner.y = float(y)
            self._inner.dx = int(dx) if dx != 0 else 1
            self._inner.dy = int(dy) if dy != 0 else 0
            self._inner.velocidad = velocidad
            self._inner.tamano = tamano
            self._inner.activo = True
        else:
            # legacy expects integer directions
            self._inner = LegacyProy(x, y, dx, dy, velocidad=velocidad, tamano=tamano)

    @property
    def x(self):
        return float(self._inner.x)

    @property
    def y(self):
        return float(self._inner.y)

    @property
    def tamano(self):
        return int(getattr(self._inner, 'tamano', 8))

    def mover(self):
        try:
            self._inner.mover()
        except Exception:
            # emulate movement
            try:
                self._inner.x += getattr(self._inner, 'dx', 1) * getattr(self._inner, 'velocidad', 10)
                self._inner.y += getattr(self._inner, 'dy', 0) * getattr(self._inner, 'velocidad', 10)
            except Exception:
                pass

    def rect(self):
        return int(self.x), int(self.y), self.tamano, self.tamano

