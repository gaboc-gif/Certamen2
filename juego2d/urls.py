from django.urls import path
from . import views
from .api import game_api

urlpatterns = [
    path('', views.juego_canvas, name='juego_canvas'),
    path('api/iniciar/', game_api.iniciar_juego, name='iniciar_juego'),
    path('api/estado/', game_api.obtener_estado, name='obtener_estado'),
    path('api/mover/', game_api.mover_jugador, name='mover_jugador'),
]
