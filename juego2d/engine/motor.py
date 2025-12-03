from .jugador import Jugador
from .enemigo import Enemigo
from .pared import Pared
from .premio import Premio
from .proyectil import Proyectil
from .laberinto import Laberinto
import time

class MotorJuego:
    def __init__(self, W=1000, H=700, use_legacy: bool = False):
        self.W = W
        self.H = H
        self.use_legacy = use_legacy
        self.jugador = None
        self.tipo_jugador = "jugador1"
        self.paredes = []
        self.enemigos = []
        self.objetos = []
        self.proyectiles = []
        self.premio = None
        self.nivel_actual = 1
        self.ultimo_tick = time.time()
        
        # ========== NUEVO: Sistema completo de juego ==========
        self.estado_juego = "MENU"  # MENU, JUGANDO, VICTORIA, GAME_OVER
        self.puntaje = 0
        self.tiempo_inicio = None
        self.enemigos_eliminados = 0
        self.paredes_destruidas = 0

    def iniciar(self, nivel=1, tipo_jugador="jugador1"):
        """Inicia el juego con nivel y tipo de jugador específico"""
        self.tipo_jugador = tipo_jugador
        self.estado_juego = "JUGANDO"
        self.tiempo_inicio = time.time()
        self.puntaje = 0
        self.enemigos_eliminados = 0
        self.paredes_destruidas = 0
        self.cargar_nivel(nivel)
        self.ultimo_tick = time.time()
        print(f"🎮 Juego iniciado - Nivel {nivel} - Jugador: {tipo_jugador}")

    def _get_jugador_imagen(self):
        """Obtiene la ruta de imagen según el tipo de jugador"""
        if self.tipo_jugador == "jugador2":
            return "/static/juego2d/sprites/Jumpking2.png"
        return "/static/juego2d/sprites/Jumpking.png"

    def _configurar_jugador_por_tipo(self):
        """Configura estadísticas según el tipo de jugador"""
        if not self.jugador:
            return
            
        if self.tipo_jugador == "jugador1":
            # Jumpking: Balanceado
            self.jugador.velocidad = 5
            self.jugador.vida = 100
            self.jugador.vida_maxima = 100
            print("⚔️ Jugador 1 seleccionado: Jumpking (Balanceado)")
        elif self.tipo_jugador == "jugador2":
            # Jumpking 2.0: Más rápido, menos vida
            self.jugador.velocidad = 7
            self.jugador.vida = 75
            self.jugador.vida_maxima = 75
            print("⚡ Jugador 2 seleccionado: Jumpking 2.0 (Rápido)")

    def cargar_nivel(self, nivel):
        self.paredes = []
        self.enemigos = []
        self.objetos = []
        self.proyectiles = []
        self.premio = None
        self.nivel_actual = nivel

        # --- 1. CREAR JUGADOR ---
        if self.use_legacy:
            try:
                from juego2d.legacy.wrappers import LegacyJugadorWrapper
                self.jugador = LegacyJugadorWrapper(
                    self.W, self.H, 
                    imagen_path=self._get_jugador_imagen()
                )
            except Exception:
                self.jugador = Jugador(
                    W=self.W, H=self.H, 
                    imagen_path=self._get_jugador_imagen()
                )
        else:
            self.jugador = Jugador(
                W=self.W, H=self.H, 
                imagen_path=self._get_jugador_imagen()
            )
        
        # Aplicar estadísticas
        self._configurar_jugador_por_tipo()

        # --- 2. GENERAR NIVEL ---
        if nivel == 1:
            print("🏰 Generando Nivel 1...")
            cols, rows = 12, 10
            margin = 20
            cell_size = min((self.W - 2*margin)//cols, (self.H - 2*margin)//rows)
            min_cell = max(self.jugador.ancho + 14, self.jugador.alto + 14)
            if cell_size < min_cell:
                desired = min_cell
                while cols > 3 and (2*margin + cols * desired) > self.W:
                    cols -= 1
                while rows > 3 and (2*margin + rows * desired) > self.H:
                    rows -= 1
                cell_size = min((self.W - 2*margin)//cols, (self.H - 2*margin)//rows)
                if cell_size < desired:
                    cell_size = desired
            lab = Laberinto(cols, rows, cell_size=cell_size, margin=margin, grosor=6)
            lab.generar()
            self.paredes = lab.to_paredes()
            (sx, sy), (ex, ey) = lab.entrada_salida()
            self.jugador.x = int(sx - self.jugador.ancho//2)
            self.jugador.y = int(sy - self.jugador.alto//2)
            self.premio = Premio(int(ex), int(ey), imagen_path="/static/juego2d/sprites/Premio.png")
            if self.use_legacy:
                try:
                    from juego2d.legacy.wrappers import LegacyPremioWrapper
                    self.premio = LegacyPremioWrapper(int(ex), int(ey), imagen_path="/static/juego2d/sprites/Premio.png")
                except Exception:
                    pass
            try:
                cx_obj, cy_obj = lab.cell_center(2, 2)
            except Exception:
                cx_obj, cy_obj = sx + cell_size*2, sy + cell_size*2
            self.objetos.append({"x": int(cx_obj), "y": int(cy_obj), "imagen": "/static/juego2d/sprites/Poderpoderoso.png", "tamano": 40})
            try:
                cx_e, cy_e = lab.cell_center(rows//2, cols//2)
            except Exception:
                cx_e, cy_e = int(self.W/2), int(self.H/2)
            if self.use_legacy:
                try:
                    from juego2d.legacy.Enemigo import Enemigo as LegacyEnemigo
                    enemigo_chaser = LegacyEnemigo(int(cx_e), int(cy_e), velocidad=2, imagen_path="/static/juego2d/sprites/Enemigo.png", W=self.W, H=self.H)
                except Exception:
                    enemigo_chaser = Enemigo(int(cx_e), int(cy_e), velocidad=2, imagen_path="/static/juego2d/sprites/Enemigo.png", W=self.W, H=self.H)
            else:
                enemigo_chaser = Enemigo(int(cx_e), int(cy_e), velocidad=2, imagen_path="/static/juego2d/sprites/Enemigo.png", W=self.W, H=self.H)
            enemigo_chaser.tipo_movimiento = 'perseguidor'
            self.enemigos.append(enemigo_chaser)
            print(f"✅ Nivel 1 generado: {len(self.paredes)} paredes, {len(self.enemigos)} enemigos")

        elif nivel == 2:
            print("🏰 Generando Nivel 2...")
            cols, rows = 18, 12
            margin = 20
            cell_size = min((self.W - 2*margin)//cols, (self.H - 2*margin)//rows)
            min_cell = max(self.jugador.ancho + 14, self.jugador.alto + 14)
            if cell_size < min_cell:
                desired = min_cell
                while cols > 3 and (2*margin + cols * desired) > self.W:
                    cols -= 1
                while rows > 3 and (2*margin + rows * desired) > self.H:
                    rows -= 1
                cell_size = min((self.W - 2*margin)//cols, (self.H - 2*margin)//rows)
                if cell_size < desired:
                    cell_size = desired
            lab = Laberinto(cols, rows, cell_size=cell_size, margin=margin, grosor=6)
            lab.generar()
            self.paredes = lab.to_paredes()
            (sx, sy), (ex, ey) = lab.entrada_salida()
            self.jugador.x = int(sx - self.jugador.ancho//2)
            self.jugador.y = int(sy - self.jugador.alto//2)
            try:
                cx_obj, cy_obj = lab.cell_center(3, 3)
            except Exception:
                cx_obj, cy_obj = sx + cell_size*3, sy + cell_size*3
            self.objetos.append({"x": int(cx_obj), "y": int(cy_obj), "imagen": "/static/juego2d/sprites/Poderpoderoso.png", "tamano": 40})
            self.premio = Premio(int(ex), int(ey), imagen_path="/static/juego2d/sprites/Premio.png")
            if self.use_legacy:
                try:
                    from juego2d.legacy.Enemigo import Enemigo as LegacyEnemigo
                    enemigo_patrol_h = LegacyEnemigo(300, 50, velocidad=3, imagen_path="/static/juego2d/sprites/Enemigo.png", W=self.W, H=self.H)
                except Exception:
                    enemigo_patrol_h = Enemigo(300, 50, velocidad=3, imagen_path="/static/juego2d/sprites/Enemigo.png", W=self.W, H=self.H)
            else:
                enemigo_patrol_h = Enemigo(300, 50, velocidad=3, imagen_path="/static/juego2d/sprites/Enemigo.png", W=self.W, H=self.H)
            enemigo_patrol_h.tipo_movimiento = 'patrulla_h'
            self.enemigos.append(enemigo_patrol_h)
            if self.use_legacy:
                try:
                    from juego2d.legacy.Enemigo import Enemigo as LegacyEnemigo
                    enemigo_patrol_v = LegacyEnemigo(700, 600, velocidad=3, imagen_path="/static/juego2d/sprites/Enemigo.png", W=self.W, H=self.H)
                except Exception:
                    enemigo_patrol_v = Enemigo(700, 600, velocidad=3, imagen_path="/static/juego2d/sprites/Enemigo.png", W=self.W, H=self.H)
            else:
                enemigo_patrol_v = Enemigo(700, 600, velocidad=3, imagen_path="/static/juego2d/sprites/Enemigo.png", W=self.W, H=self.H)
            enemigo_patrol_v.tipo_movimiento = 'patrulla_v'
            self.enemigos.append(enemigo_patrol_v)
            try:
                cx_e, cy_e = lab.cell_center(rows//2, cols//2)
            except Exception:
                cx_e, cy_e = int(self.W/2), int(self.H/2)
            if self.use_legacy:
                try:
                    from juego2d.legacy.Enemigo import Enemigo as LegacyEnemigo
                    enemigo_chaser = LegacyEnemigo(int(cx_e), int(cy_e), velocidad=2, imagen_path="/static/juego2d/sprites/Enemigo.png", W=self.W, H=self.H)
                except Exception:
                    enemigo_chaser = Enemigo(int(cx_e), int(cy_e), velocidad=2, imagen_path="/static/juego2d/sprites/Enemigo.png", W=self.W, H=self.H)
            else:
                enemigo_chaser = Enemigo(int(cx_e), int(cy_e), velocidad=2, imagen_path="/static/juego2d/sprites/Enemigo.png", W=self.W, H=self.H)
            enemigo_chaser.tipo_movimiento = 'perseguidor'
            self.enemigos.append(enemigo_chaser)
            print(f"✅ Nivel 2 generado: {len(self.paredes)} paredes, {len(self.enemigos)} enemigos")

    def obtener_estado(self):
        now = time.time()
        
        # Solo actualizar si estamos jugando
        if self.estado_juego == "JUGANDO":
            if now - self.ultimo_tick > 0.03:
                try:
                    # delta_time para actualizar estados temporales
                    delta_time = now - self.ultimo_tick
                    # actualizar jugador (invulnerabilidad, poder)
                    try:
                        if self.jugador:
                            self.jugador.update(delta_time)
                    except Exception:
                        pass

                    self._actualizar_enemigos()
                    self._actualizar_proyectiles()
                    
                    # Verificar si jugador murió
                    if self.jugador and self.jugador.vida <= 0:
                        self.estado_juego = "GAME_OVER"
                        print("💀 ¡GAME OVER! Jugador sin vida")
                        
                except Exception as e:
                    print(f"❌ Error en actualización: {e}")
                self.ultimo_tick = now
        
        # Construir estado completo
        estado = {
            "estado": self.estado_juego,
            "W": self.W,
            "H": self.H,
            "nivel": self.nivel_actual,
            "puntaje": self.puntaje,
            "jugador": None,
            "enemigos": [],
            "paredes": [],
            "objetos": self.objetos,
            "premio": None,
            "proyectiles": []
        }
        
        # Calcular tiempo transcurrido
        if self.tiempo_inicio and self.estado_juego == "JUGANDO":
            estado["tiempo"] = int(now - self.tiempo_inicio)
        
        if self.jugador:
            estado["jugador"] = {
                "x": int(self.jugador.x), 
                "y": int(self.jugador.y), 
                "imagen": self.jugador.imagen_path, 
                "tamano": self.jugador.ancho,
                "vida": getattr(self.jugador, 'vida', 100),
                "vida_maxima": getattr(self.jugador, 'vida_maxima', 100),
                "poder": getattr(self.jugador, 'poder', False),
                "invulnerable": getattr(self.jugador, 'invulnerable', False)
            }
        
        for e in self.enemigos:
            estado["enemigos"].append({
                "x": int(e.x), 
                "y": int(e.y), 
                "imagen": e.imagen_path, 
                "tamano": e.tamano,
                "tipo": getattr(e, 'tipo_movimiento', 'perseguidor')
            })
        
        for p in self.paredes:
            if not p.esta_rota:
                estado["paredes"].append({
                    "x": p.x, 
                    "y": p.y, 
                    "ancho": p.ancho, 
                    "largo": p.largo
                })
        
        for p in self.proyectiles:
            estado["proyectiles"].append({
                "x": int(p.x), 
                "y": int(p.y), 
                "tamano": p.tamano
            })
        
        if self.premio:
            estado["premio"] = {
                "x": self.premio.x, 
                "y": self.premio.y, 
                "imagen": self.premio.imagen, 
                "activo": self.premio.activo
            }
        
        return estado

    def mover_jugador(self, direccion):
        dx = dy = 0
        step = self.jugador.velocidad
        if direccion == 'arriba':
            dy = -step
        elif direccion == 'abajo':
            dy = step
        elif direccion == 'izquierda':
            dx = -step
        elif direccion == 'derecha':
            dx = step
        
        # Comprobación de colisiones con paredes
        new_x = self.jugador.x + dx
        new_y = self.jugador.y + dy
        puede = True
        
        for pared in list(self.paredes):
            if pared.esta_rota:
                continue
            if pared.colisiona_rect(new_x, new_y, self.jugador.ancho, self.jugador.alto):
                if self.jugador.poder:
                    # Romper pared con poder
                    pared.esta_rota = True
                    try:
                        self.paredes.remove(pared)
                        self.puntaje += 10
                        self.paredes_destruidas += 1
                        print(f"🧱 Pared destruida! Puntos: +10")
                    except ValueError:
                        pass
                else:
                    puede = False
                    break
        
        if puede:
            self.jugador.x = max(0, min(self.W - self.jugador.ancho, new_x))
            self.jugador.y = max(0, min(self.H - self.jugador.alto, new_y))
        
        # Recoger objetos (power-ups)
        for obj in list(self.objetos):
            ox, oy = obj["x"], obj["y"]
            ot = int(obj.get("tamano", 40))
            cx_j = int(self.jugador.x + self.jugador.ancho//2)
            cy_j = int(self.jugador.y + self.jugador.alto//2)
            import math
            
            # Colisión más precisa
            if math.hypot(cx_j - ox, cy_j - oy) < (self.jugador.ancho + ot) // 3:
                self.jugador.activar_poder(duracion=8.0)
                self.puntaje += 50
                try:
                    self.objetos.remove(obj)
                    print(f"✨ Power-up obtenido! Puntos: +50")
                except ValueError:
                    pass
        
        # Actualizar temporizador de poder
        if self.jugador.poder:
            tiempo_restante = self.jugador.actualizar_poder()
            if tiempo_restante == 0:
                print("🔋 Poder desactivado")
        
        # Actualizar enemigos y proyectiles
        self._actualizar_enemigos()
        self._actualizar_proyectiles()
        
        # Comprobar premio
        if self.premio and self.premio.activo:
            if self.premio.recoger(self.jugador):
                # Puntos por completar nivel
                self.puntaje += 500
                print(f"🏆 Premio obtenido! Puntos: +500")
                
                if self.nivel_actual == 1:
                    # Avanzar al nivel 2
                    current_type = self.tipo_jugador
                    self.cargar_nivel(2)
                    self.tipo_jugador = current_type
                    self._configurar_jugador_por_tipo()
                    print("🚀 ¡Nivel 2 cargado!")
                else:
                    # Victoria
                    self.estado_juego = "VICTORIA"
                    print("🎉 ¡VICTORIA! Juego completado")
        
        return True

    def disparar(self):
        dx, dy = self.jugador.direccion_disparo()
        px = int(self.jugador.x + self.jugador.ancho//2)
        py = int(self.jugador.y + self.jugador.alto//2)
        
        # Solo disparar si tiene poder activo
        if not getattr(self.jugador, "poder", False):
            print("❌ No se puede disparar sin poder")
            return False

        if self.use_legacy:
            try:
                from juego2d.legacy.wrappers import LegacyProyectilWrapper
                proj = LegacyProyectilWrapper(px, py, dx, dy, owner=self.jugador)
            except Exception:
                proj = Proyectil(px, py, dx, dy, owner=self.jugador)
        else:
            proj = Proyectil(px, py, dx, dy, owner=self.jugador)
        
        self.proyectiles.append(proj)
        print(f"🔫 Proyectil disparado! Total: {len(self.proyectiles)}")
        return True

    def _actualizar_proyectiles(self):
        for p in list(self.proyectiles):
            p.mover()
            
            # Fuera de pantalla
            if p.x < 0 or p.y < 0 or p.x > self.W or p.y > self.H:
                try:
                    self.proyectiles.remove(p)
                except ValueError:
                    pass
                continue
            
            # Colisión con enemigos
            for e in list(self.enemigos):
                if (p.x < e.x + e.tamano and p.x + p.tamano > e.x and
                    p.y < e.y + e.tamano and p.y + p.tamano > e.y):
                    try:
                        self.enemigos.remove(e)
                        self.puntaje += 100
                        self.enemigos_eliminados += 1
                        print(f"🎯 Enemigo eliminado! Puntos: +100")
                    except ValueError:
                        pass
                    try:
                        self.proyectiles.remove(p)
                    except ValueError:
                        pass
                    break
            
            # Colisión con paredes
            for pared in list(self.paredes):
                if pared.esta_rota:
                    continue
                if pared.colisiona_rect(int(p.x), int(p.y), p.tamano, p.tamano):
                    owner = getattr(p, "owner", None)
                    if hasattr(owner, "poder") and owner.poder:
                        # Poder activo: destruye la pared
                        pared.esta_rota = True
                        try:
                            self.paredes.remove(pared)
                            self.puntaje += 10
                            self.paredes_destruidas += 1
                            print(f"🧱 Pared destruida por proyectil! Puntos: +10")
                        except ValueError:
                            pass
                    try:
                        self.proyectiles.remove(p)
                    except ValueError:
                        pass
                    break

    def _actualizar_enemigos(self):
        current_time = time.time()
        delta_time = current_time - self.ultimo_tick if self.ultimo_tick else 0.016
        
        for enemigo in list(self.enemigos):
            # Movimiento según tipo
            if enemigo.tipo_movimiento == 'perseguidor':
                enemigo.mover_hacia_jugador(self.jugador, self.paredes)
            elif enemigo.tipo_movimiento == 'patrulla_h':
                enemigo.patrullar_horizontal(self.paredes)
            elif enemigo.tipo_movimiento == 'patrulla_v':
                enemigo.patrullar_vertical(self.paredes)
            
            # Comprobar daño al jugador (nueva lógica)
            if hasattr(enemigo, 'tocar_jugador_con_dano'):
                # Usar el nuevo método con daño
                if enemigo.tocar_jugador_con_dano(self.jugador, delta_time):
                    print(f"💥 ¡Daño recibido! Vida: {self.jugador.vida}/{self.jugador.vida_maxima}")
            else:
                # Método antiguo (para compatibilidad)
                if enemigo.tocar_jugador(self.jugador) and not self.jugador.poder:
                    # Reiniciar nivel (compatibilidad)
                    current_type = self.tipo_jugador
                    self.cargar_nivel(self.nivel_actual)
                    self.tipo_jugador = current_type
                    self._configurar_jugador_por_tipo()
                    break