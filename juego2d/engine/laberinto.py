import random
from .pared import Pared
# la logica de mi certamen 1 en cuanto a la generacion del laberinto era sumamente basica y no funcionaba del todo bien
# asi que decidi buscar un modelo de generacion aletorio de laberintos que fuera simple y funcional  
class Laberinto:
    def __init__(self, cols, rows, cell_size=60, margin=20, grosor=5):
        self.cols = cols
        self.rows = rows
        self.cell_size = cell_size
        self.margin = margin
        self.grosor = grosor
        self.walls = [[[True, True, True, True] for _ in range(cols)] for _ in range(rows)]

    def _neighbours(self, r, c):
        n = []
        if r > 0: n.append((r-1, c, 0))    # North
        if c < self.cols-1: n.append((r, c+1, 1))  # East
        if r < self.rows-1: n.append((r+1, c, 2))  # South
        if c > 0: n.append((r, c-1, 3))    # West
        return n

    def generar(self):
        stack = []
        visited = [[False]*self.cols for _ in range(self.rows)]
        start_r = random.randrange(self.rows)
        start_c = random.randrange(self.cols)
        stack.append((start_r, start_c))
        visited[start_r][start_c] = True

        while stack:
            r, c = stack[-1]
            neigh = [(nr,nc,d) for (nr,nc,d) in self._neighbours(r,c) if not visited[nr][nc]]
            if not neigh:
                stack.pop()
                continue
            nr, nc, direction = random.choice(neigh)
            opposite = (direction + 2) % 4
            self.walls[r][c][direction] = False
            self.walls[nr][nc][opposite] = False
            visited[nr][nc] = True
            stack.append((nr, nc))

    def _cell_coords(self, r, c):
        x = self.margin + c * self.cell_size
        y = self.margin + r * self.cell_size
        return x, y

    def cell_center(self, r, c):
        x, y = self._cell_coords(r, c)
        return x + self.cell_size//2, y + self.cell_size//2

    def to_paredes(self):
        paredes = []
        seen = set()
        for r in range(self.rows):
            for c in range(self.cols):
                x, y = self._cell_coords(r, c)
                if self.walls[r][c][0]:
                    coords = (x, y, x + self.cell_size, y)
                    if coords not in seen:
                        seen.add(coords)
                        pared = Pared(x, y, self.cell_size, 1, esta_rota=False)
                        paredes.append(pared)
                if self.walls[r][c][1]:
                    coords = (x + self.cell_size, y, x + self.cell_size, y + self.cell_size)
                    if coords not in seen:
                        seen.add(coords)
                        pared = Pared(x + self.cell_size, y, 1, self.cell_size, esta_rota=False)
                        paredes.append(pared)
                if self.walls[r][c][2]:
                    coords = (x, y + self.cell_size, x + self.cell_size, y + self.cell_size)
                    if coords not in seen:
                        seen.add(coords)
                        pared = Pared(x, y + self.cell_size, self.cell_size, 1, esta_rota=False)
                        paredes.append(pared)
                if self.walls[r][c][3]:
                    coords = (x, y, x, y + self.cell_size)
                    if coords not in seen:
                        seen.add(coords)
                        pared = Pared(x, y, 1, self.cell_size, esta_rota=False)
                        paredes.append(pared)
        return paredes

    def entrada_salida(self):
        ex, ey = self._cell_coords(0, 0)
        sx, sy = self._cell_coords(self.rows-1, self.cols-1)
        cx_start = ex + self.cell_size//2
        cy_start = ey + self.cell_size//2
        cx_end = sx + self.cell_size//2
        cy_end = sy + self.cell_size//2
        return (cx_start, cy_start), (cx_end, cy_end)
