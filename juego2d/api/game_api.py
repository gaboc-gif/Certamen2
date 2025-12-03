from django.http import JsonResponse
from ..engine.motor import MotorJuego

# Implementación simple y estable de la API para desarrollo
motor = MotorJuego(use_legacy=True)

def iniciar_juego(request):
    nivel = int(request.GET.get("nivel", 1))
    tipo = request.GET.get("tipo", "jugador1")
    motor.iniciar(nivel, tipo_jugador=tipo)
    return JsonResponse({"ok": True, "mensaje": f"Juego iniciado nivel {nivel}", "tipo": tipo})

def obtener_estado(request):
    if motor is None:
        return JsonResponse({"error": "Juego no iniciado"}, status=400)
    return JsonResponse(motor.obtener_estado())

def mover_jugador(request):
    direccion = request.GET.get("direccion", "")
    if direccion == "disparar":
        motor.disparar()
        return JsonResponse({"ok": True, "accion": "disparar"})
    motor.mover_jugador(direccion)
    return JsonResponse({"ok": True, "posicion": {"x": int(motor.jugador.x), "y": int(motor.jugador.y)}})