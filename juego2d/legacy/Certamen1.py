import cv2
import numpy as np
import time
import random
import os
from Jugador import Jugador
from Pared import Pared
from Laberinto import Laberinto
from Objeto import Objeto
from Premio import Premio
from Enemigo import Enemigo
from Proyectil import Proyectil

H, W = 700, 1000
ESTADO = 'MENU'
NIVEL_ACTUAL = 1

_BASE = os.path.dirname(__file__)
def _res(path):
    if os.path.isabs(path):
        return path
    p1 = os.path.join(_BASE, path)
    if os.path.exists(p1):
        return p1
    p2 = os.path.join(os.getcwd(), path)
    return p2

jugador = Jugador(W, H)
img_pj1 = _res('Jumpking.png')
img_pj2 = _res('Jumpking2.png')

def cargar_nivel(nivel):
    paredes = []
    enemigos = []
    objetos = []
    premio = None

    if nivel == 1:
        cols, rows = 12, 10
        margin = 20
        cell_size = min((W - 2*margin)//cols, (H - 2*margin)//rows)
        min_cell = max(jugador.ancho + 14, jugador.alto + 14) 
        if cell_size < min_cell:
            desired = min_cell
            while cols > 3 and (2*margin + cols * desired) > W:
                cols -= 1
            while rows > 3 and (2*margin + rows * desired) > H:
                rows -= 1
            cell_size = min((W - 2*margin)//cols, (H - 2*margin)//rows)
            if cell_size < desired:
                cell_size = desired
        lab = Laberinto(cols, rows, cell_size=cell_size, margin=margin, grosor=6)
        lab.generar()
        paredes = lab.to_paredes()
        (sx, sy), (ex, ey) = lab.entrada_salida()
        jugador.x = int(sx - jugador.ancho//2)
        jugador.y = int(sy - jugador.alto//2)
        premio = Premio(int(ex), int(ey), _res('Premio.png'))
        try:
            cx_obj, cy_obj = lab.cell_center(2, 2)
        except Exception:
            cx_obj, cy_obj = sx + cell_size*2, sy + cell_size*2
        objetos.append(Objeto(int(cx_obj), int(cy_obj), _res('Poderpoderoso.png')))
        try:
            cx_e, cy_e = lab.cell_center(rows//2, cols//2)
        except Exception:
            cx_e, cy_e = int(W/2), int(H/2)
        
        # ENEMIGO 1: Perseguidor en el nivel 1 solo hay un Enemigo y es de este tipo 
        enemigo_chaser = Enemigo(int(cx_e), int(cy_e), velocidad=2, imagen_path=_res('Enemigo.png'), W=W, H=H)
        enemigo_chaser.tipo_movimiento = 'perseguidor'
        enemigos.append(enemigo_chaser)


    elif nivel == 2:
        cols, rows = 18, 12
        margin = 20
        cell_size = min((W - 2*margin)//cols, (H - 2*margin)//rows)
        min_cell = max(jugador.ancho + 14, jugador.alto + 14)
        if cell_size < min_cell:
            desired = min_cell
            while cols > 3 and (2*margin + cols * desired) > W:
                cols -= 1
            while rows > 3 and (2*margin + rows * desired) > H:
                rows -= 1
            cell_size = min((W - 2*margin)//cols, (H - 2*margin)//rows)
            if cell_size < desired:
                cell_size = desired
        lab2 = Laberinto(cols, rows, cell_size=cell_size, margin=margin, grosor=6)
        lab2.generar()
        paredes = lab2.to_paredes()
        (sx, sy), (ex, ey) = lab2.entrada_salida()
        jugador.x = int(sx - jugador.ancho//2)
        jugador.y = int(sy - jugador.alto//2)
        try:
            cx_obj, cy_obj = lab2.cell_center(3, 3)
        except Exception:
            cx_obj, cy_obj = sx + cell_size*3, sy + cell_size*3
        objetos.append(Objeto(int(cx_obj), int(cy_obj), _res('Poderpoderoso.png')))
        premio = Premio(int(ex), int(ey), _res('Premio.png'))
        
        # ENEMIGO 1: Patrullero 1 
        enemigo_patrol_h = Enemigo(300, 50, velocidad=3, imagen_path=_res('Enemigo.png'), W=W, H=H)
        enemigo_patrol_h.tipo_movimiento = 'patrulla_h' 
        enemigos.append(enemigo_patrol_h)
        
        # ENEMIGO 2: Patrullero 2
        enemigo_patrol_v = Enemigo(700, 600, velocidad=3, imagen_path=_res('Enemigo.png'), W=W, H=H)
        enemigo_patrol_v.tipo_movimiento = 'patrulla_v' 
        enemigos.append(enemigo_patrol_v)
        # Se añaden 2 enemigos patrulleros para variar el reto del nivel 2 horizontal y vertical.
        # ENEMIGO 3: Perseguidor
        try:
             cx_e, cy_e = lab2.cell_center(rows//2, cols//2)
        except Exception:
             cx_e, cy_e = int(W/2), int(H/2)
        enemigo_chaser = Enemigo(int(cx_e), int(cy_e), velocidad=2, imagen_path=_res('Enemigo.png'), W=W, H=H)
        enemigo_chaser.tipo_movimiento = 'perseguidor'
        enemigos.append(enemigo_chaser)
        
    return paredes, objetos, premio, enemigos


def main():
    global NIVEL_ACTUAL, ESTADO, jugador
    paredes, objetos_lista, premio, enemigos_lista = cargar_nivel(NIVEL_ACTUAL)
    proyectiles = []

    cv2.namedWindow('Laberinto')

    while True:
        img = np.full((H, W, 3), 255, dtype=np.uint8)
        key = cv2.waitKey(20) & 0xFF

        if key == 27 or key == ord('q'):
            break

        if ESTADO == 'MENU':
            cv2.putText(img, 'SELECCIONA PERSONAJE', (250, 200), cv2.FONT_HERSHEY_SIMPLEX, 1, (0,0,0), 2)
            cv2.putText(img, 'Presiona 1: Jumpking Clasico', (300, 300), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0,0,200), 2)
            cv2.putText(img, 'Presiona 2: Jumpking Rosa', (300, 350), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (200,0,0), 2)

            if key == ord('1'):
                jugador.cargar_imagen(img_pj1)
                ESTADO = 'JUEGO'
            elif key == ord('2'):
                jugador.cargar_imagen(img_pj2)
                ESTADO = 'JUEGO'

        elif ESTADO == 'JUEGO':
            vx, vy = jugador.actualizar_posicion(key)
            x_new = jugador.x + vx
            y_new = jugador.y + vy

            puede_moverse = True
            for pared in paredes[:]:
                if pared.colisiona(jugador, vx, vy): 
                    if jugador.poder:
                        pared.esta_rota = True
                        try:
                            paredes.remove(pared)
                        except ValueError:
                            pass
                    else:
                        puede_moverse = False
                        break

            if puede_moverse:
                jugador.x = max(0, min(W - jugador.ancho, x_new))
                jugador.y = max(0, min(H - jugador.alto, y_new))

            for obj in objetos_lista:
                if obj.activo:
                    obj.dibujar(img)
                obj.recoger(jugador)

            tiempo_restante = 0.0
            if jugador.poder:
                tiempo_restante = jugador.duracion_poder - (time.time() - jugador.tiempo_poder)
                if tiempo_restante <= 0:
                    jugador.poder = False

            if key == ord('e') and jugador.poder:
                dx, dy = jugador.direccion_disparo()
                proyectiles.append(Proyectil(int(jugador.x + jugador.ancho//2), int(jugador.y + jugador.alto//2), dx, dy))

            # logica de movimiento enemigos 
            for enemigo in enemigos_lista[:]:
                if enemigo.tipo_movimiento == 'perseguidor':
                    enemigo.mover_hacia_jugador(jugador, paredes)
                elif enemigo.tipo_movimiento == 'patrulla_h':
                    enemigo.patrullar_horizontal(paredes)
                elif enemigo.tipo_movimiento == 'patrulla_v':
                    enemigo.patrullar_vertical(paredes)

                enemigo.dibujar(img)
                if enemigo.tocar_jugador(jugador) and not jugador.poder:
                    cv2.putText(img, 'MUERTO!', (int(jugador.x), int(jugador.y) - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0,0,255), 2)
                    
                    # Reinicia el nivel
                    paredes, objetos_lista, premio, enemigos_lista = cargar_nivel(NIVEL_ACTUAL)
                    proyectiles.clear()
                    break

            for p in proyectiles[:]:
                p.mover()
                p.dibujar(img)
                if p.x < 0 or p.x > W or p.y < 0 or p.y > H:
                    proyectiles.remove(p)
                    continue
                for enemigo in enemigos_lista[:]:
                    # Colisión de proyectil con enemigo (si funcionara)
                    if (p.x < enemigo.x + enemigo.tamano and p.x + p.tamano > enemigo.x and
                        p.y < enemigo.y + enemigo.tamano and p.y + p.tamano > enemigo.y):
                        try:
                            enemigos_lista.remove(enemigo)
                        except ValueError:
                            pass
                        try:
                            proyectiles.remove(p)
                        except ValueError:
                            pass
                        break

            for pared in paredes:
                pared.dibujar(img)

            if premio and premio.activo:
                premio.dibujar(img)

            if premio and premio.recoger(jugador):
                if NIVEL_ACTUAL == 1:
                    NIVEL_ACTUAL = 2
                    cv2.putText(img, 'NIVEL 2!', (300, 350), cv2.FONT_HERSHEY_SIMPLEX, 2, (0,200,0), 5)
                    cv2.imshow('Laberinto', img)
                    cv2.waitKey(1200)
                    paredes, objetos_lista, premio, enemigos_lista = cargar_nivel(NIVEL_ACTUAL)
                    proyectiles.clear()
                else:
                    ESTADO = 'GANASTE'

            if jugador.imagen is not None:
                jugador.dibujar(img)

            cv2.putText(img, f'NIVEL: {NIVEL_ACTUAL}', (850, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0,0,0), 2)
            if jugador.poder:
                cv2.putText(img, f'PODER: {tiempo_restante:.1f}s', (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0,0,255), 2)
            if key == ord('r'):
                paredes, objetos_lista, premio, enemigos_lista = cargar_nivel(NIVEL_ACTUAL)

        elif ESTADO == 'GANASTE':
            cv2.putText(img, 'JUEGO COMPLETADO!', (200, 350), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0,255,0), 4)
            cv2.imshow('Laberinto', img)
            cv2.waitKey(3000)
            break

        cv2.imshow('Laberinto', img)

    cv2.destroyAllWindows()


if __name__ == '__main__':
    main()
