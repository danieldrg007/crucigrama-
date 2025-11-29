import copy
from collections import deque

class CrosswordSolver:
    def __init__(self, grid, words):
        self.grid = [list(row) for row in grid]
        self.words = set(words)
        self.rows = len(grid)
        self.cols = len(grid[0])
        self.visited_nodes = 0
        self.trace = []  # Lista para guardar el historial

    def get_empty_slot(self, grid):
        """Busca el primer slot vacío (fila, col, direccion, longitud)"""
        for r in range(self.rows):
            for c in range(self.cols):
                # Busca '-' o letras que necesiten completarse
                if grid[r][c] == '-' or (grid[r][c].isalpha() and self._needs_filling(grid, r, c)):
                    # Revisar Horizontal
                    if c == 0 or grid[r][c-1] == '#':
                        length = self._get_len(grid, r, c, 'H')
                        if length > 1 and not self._is_filled(grid, r, c, length, 'H'):
                            return (r, c, 'H', length)
                    # Revisar Vertical
                    if r == 0 or grid[r-1][c] == '#':
                        length = self._get_len(grid, r, c, 'V')
                        if length > 1 and not self._is_filled(grid, r, c, length, 'V'):
                            return (r, c, 'V', length)
        return None

    def _get_len(self, grid, r, c, direction):
        length = 0
        if direction == 'H':
            while c + length < self.cols and grid[r][c+length] != '#': length += 1
        else:
            while r + length < self.rows and grid[r+length][c] != '#': length += 1
        return length

    def _is_filled(self, grid, r, c, length, direction):
        """Verifica si el slot ya está lleno de letras completas"""
        for k in range(length):
            curr_char = grid[r][c+k] if direction == 'H' else grid[r+k][c]
            if not curr_char.isalpha(): return False
        return True

    def _needs_filling(self, grid, r, c):
        # Si encontramos una letra, verificamos si es parte de una palabra incompleta
        return True

    def is_valid(self, grid, word, r, c, direction):
        """Verifica que la palabra cruce correctamente con letras existentes"""
        for i in range(len(word)):
            curr_r, curr_c = (r, c+i) if direction == 'H' else (r+i, c)
            cell = grid[curr_r][curr_c]
            if cell != '-' and cell != word[i]: return False
        return True

    def place_word(self, grid, word, r, c, direction):
        """Escribe la palabra en el grid"""
        new_grid = [row[:] for row in grid]
        for i in range(len(word)):
            if direction == 'H': new_grid[r][c+i] = word[i]
            else: new_grid[r+i][c] = word[i]
        return new_grid

    # --- MOTORES DE BÚSQUEDA ---

    def solve(self, algorithm='dfs'):
        self.visited_nodes = 0
        self.trace = [] # Reiniciar historial
        
        if algorithm == 'bfs':
            solution = self._bfs_algorithm()
        else:
            solution = self._dfs_recursive(self.grid)
            
        return solution, self.trace # <--- RETORNA 2 VALORES AQUÍ

    def _dfs_recursive(self, current_grid):
        slot = self.get_empty_slot(current_grid)
        if slot is None: return current_grid # ¡Solución!

        r, c, direction, length = slot
        self.visited_nodes += 1
        
        candidates = [w for w in self.words if len(w) == length]

        for word in candidates:
            if self.is_valid(current_grid, word, r, c, direction):
                # Log para el árbol visual
                self.trace.append(f"[{self.visited_nodes}] Probando '{word}' en ({r},{c}) {direction}")
                
                next_grid = self.place_word(current_grid, word, r, c, direction)
                result = self._dfs_recursive(next_grid)
                if result: return result
                
                self.trace.append(f"--- Backtracking: '{word}' no funcionó.")
        
        return None

    def _bfs_algorithm(self):
        queue = deque([(self.grid, [])]) 
        
        while queue:
            current_grid, history = queue.popleft()
            self.visited_nodes += 1
            
            slot = self.get_empty_slot(current_grid)
            if slot is None:
                self.trace = history + ["¡Solución Encontrada!"]
                return current_grid
            
            r, c, direction, length = slot
            candidates = [w for w in self.words if len(w) == length]
            
            for word in candidates:
                if self.is_valid(current_grid, word, r, c, direction):
                    step_msg = f"[{self.visited_nodes}] BFS: '{word}' en ({r},{c})"
                    next_grid = self.place_word(current_grid, word, r, c, direction)
                    queue.append((next_grid, history + [step_msg]))
        return None

# --- ESTA ES LA FUNCIÓN QUE ESTABA FALLANDO ---
def resolver_crucigrama(grid_data, word_list, algo='dfs'):
    solver = CrosswordSolver(grid_data, word_list)
    
    # Obtenemos solución y trace del método de clase
    solution, trace = solver.solve(algorithm=algo) 
    
    # Retornamos LOS 3 VALORES que espera app.py
    return solution, solver.visited_nodes, trace