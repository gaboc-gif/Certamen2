# Este módulo adapta las entidades del juego legacy a la estructura esperada por el motor de juego 2D.
from typing import List, Dict, Any

def entidad_to_dict(ent) -> Dict[str, Any]:
    return {
        "x": int(ent.x),
        "y": int(ent.y),
        "imagen": getattr(ent, 'imagen_path', None) or getattr(ent, 'ruta_imagen', None) or None,
        "tamano": int(getattr(ent, 'tamano', getattr(ent, 'ancho', 0)))
    }


def pared_to_engine_args(pared):
    x = int(pared.min_x)
    y = int(pared.min_y)
    ancho = int(pared.max_x - pared.min_x)
    alto = int(pared.max_y - pared.min_y)
    esta_rota = bool(getattr(pared, 'esta_rota', False))
    return x, y, ancho, alto, esta_rota


def crear_pared_engine(pared):
    try:
        from juego2d.engine.pared import Pared as EnginePared
    except Exception:
        return None
    x, y, ancho, alto, esta_rota = pared_to_engine_args(pared)
    return EnginePared(x, y, ancho, alto, esta_rota)


def legacy_state_to_motor_state(jugador, paredes: List, enemigos: List, objetos: List, premio, proyectiles: List):
    return {
        "nivel": None,
        "jugador": {"x": int(jugador.x), "y": int(jugador.y), "imagen": getattr(jugador, 'ruta_imagen', None) or getattr(jugador, 'imagen_path', None)},
        "enemigos": [entidad_to_dict(e) for e in enemigos],
        "paredes": [{"x": int(p.min_x), "y": int(p.min_y), "ancho": int(p.max_x - p.min_x), "largo": int(p.max_y - p.min_y)} for p in paredes],
        "objetos": [{"x": int(o.x), "y": int(o.y), "imagen": getattr(o, 'imagen_path', None)} for o in objetos],
        "premio": {"x": int(premio.x), "y": int(premio.y), "imagen": getattr(premio, 'imagen_path', None), "activo": bool(getattr(premio, 'activo', True))} if premio else None,
        "proyectiles": [{"x": int(p.x), "y": int(p.y), "tamano": int(getattr(p, 'tamano', getattr(p, 'tamano', 0)))} for p in proyectiles]
    }
