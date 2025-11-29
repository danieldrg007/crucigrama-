import copy
from typing import List, Tuple, Optional

# --- 1. CLASE PARA EL MODELO DEL CRUCIGRAMA ---
class CrosswordModel:
    def __init__(self, layout: List[str], words: List[str]):
        # Convertimos el layout visual a una matriz mutable
        self.grid = [list(row) for row in layout]
        self.words = set(words)  # Set para búsqueda rápida O(1)
        self.rows = len(self.grid)
        self.cols = len(self.grid[0])
        self.solution_grid = []
        
        # Métricas para el reporte
        self.nodes_visited = 0

    def print_grid(self, grid=None):
        if grid is None: grid = self.grid
        for row in grid:
            # Imprime bonito: '#' es bloque negro, letras son solución
            print(" ".join(row))
        print("-" * 20)

    def get_empty_slot(self, grid) -> Optional[Tuple[int, int, str, int]]:
        """
        Busca el primer espacio donde cabe una palabra (Horizontal o Vertical).
        Retorna: (fila, col, dirección, longitud)
        Dirección: 'H' (Horizontal) o 'V' (Vertical)
        """
        for r in range(self.rows):
            for c in range(self.cols):
                if grid[r][c] == '-' or grid[r][c].isalpha():
                    # Checar Horizontal
                    if c == 0 or grid[r][c-1] == '#':
                        length = 0
                        while c + length < self.cols and grid[r][c+length] != '#':
                            length += 1
                        if length > 1:
                            # Verificar si ya está completa esta palabra
                            is_filled = all(grid[r][c+k].isalpha() for k in range(length))
                            if not is_filled:
                                return (r, c, 'H', length)
                    
                    # Checar Vertical
                    if r == 0 or grid[r-1][c] == '#':
                        length = 0
                        while r + length < self.rows and grid[r+length][c] != '#':
                            length += 1
                        if length > 1:
                             # Verificar si ya está completa
                            is_filled = all(grid[r+k][c].isalpha() for k in range(length))
                            if not is_filled:
                                return (r, c, 'V', length)
        return None

    def is_valid_move(self, grid, word, r, c, direction):
        """Validación de restricciones (Constraint Satisfaction)"""
        # 1. Longitud exacta
        if len(word) != ((self.get_slot_length(grid, r, c, direction))):
            return False # (Simplificado, ya filtramos por longitud antes)

        # 2. Intersecciones (Cruces)
        for i in range(len(word)):
            curr_r, curr_c = (r, c+i) if direction == 'H' else (r+i, c)
            cell_char = grid[curr_r][curr_c]
            
            if cell_char != '-' and cell_char != word[i]:
                return False # Conflicto con letra existente
        return True

    def get_slot_length(self, grid, r, c, direction):
        length = 0
        if direction == 'H':
            while c + length < self.cols and grid[r][c+length] != '#':
                length += 1
        else:
            while r + length < self.rows and grid[r+length][c] != '#':
                length += 1
        return length

    def place_word(self, grid, word, r, c, direction):
        new_grid = [row[:] for row in grid] # Deep copy para inmutabilidad del nodo anterior
        for i in range(len(word)):
            if direction == 'H':
                new_grid[r][c+i] = word[i]
            else:
                new_grid[r+i][c] = word[i]
        return new_grid

    # --- 2. ALGORITMO DFS (RECURSIVO / BACKTRACKING) ---
    def solve_dfs(self):
        print("Iniciando búsqueda DFS...")
        self.nodes_visited = 0
        result = self._dfs_recursive(self.grid)
        return result

    def _dfs_recursive(self, current_grid):
        # 1. Encontrar variable a asignar (Slot vacío)
        slot = self.get_empty_slot(current_grid)
        
        # Caso Base: Si no hay slots, ¡Victoria!
        if slot is None:
            self.solution_grid = current_grid
            return True

        r, c, direction, length = slot
        self.nodes_visited += 1 # Para tu reporte del árbol

        # 2. Buscar valores en el dominio (Palabras candidatas)
        candidates = [w for w in self.words if len(w) == length]

        for word in candidates:
            if self.is_valid_move(current_grid, word, r, c, direction):
                # Generar nuevo nodo del árbol
                next_grid = self.place_word(current_grid, word, r, c, direction)
                
                # Descomenta esto para ver el árbol generándose en tiempo real:
                # print(f"Profundidad {self.nodes_visited}: Probando '{word}' en ({r},{c})")

                if self._dfs_recursive(next_grid):
                    return True
                
                # Backtracking implícito al salir del if y probar la siguiente palabra
        
        return False

# --- 3. DATOS DE PRUEBA (15x15) ---

# Diseño simétrico 15x15 (Estándar tipo NYT simplificado)
# '#' = Negro, '-' = Blanco
layout_15x15 = [
    "#-###-###-###-#",
    "-#---#---#---#-",
    "---------------",
    "-#---#---#---#-",
    "###-#######-###",
    "---#-------#---",
    "###-###-###-###",
    "-------#-------",
    "###-###-###-###",
    "---#-------#---",
    "###-#######-###",
    "-#---#---#---#-",
    "---------------",
    "-#---#---#---#-",
    "#-###-###-###-#"
]

# Banco de palabras pequeño para prueba (Deberías cargar un txt grande aquí)
# Nota: Para que funcione el 15x15 necesitas palabras de longitudes exactas 
# que coincidan con los huecos del layout (3, 7, 15 letras, etc).
# Aquí pongo un ejemplo genérico.
word_list = [
    "SOL", "MAR", "PAN", "LUZ", "DOS", "RES", "DIA", "MES", "AÑO", "TIA",
    "PYTHON", "CODIGO", "MODELO", "LOGICA", "REGLAS", "DATOS",
    "FUTBOL", "UNAM", "FES", "ACATLAN", "TAREA", "CLASE"
]
# NOTA IMPORTANTE: Con este diccionario pequeño el 15x15 NO se resolverá 
# porque faltan palabras de longitud 15 o 7. 
# Para probar el código, reduciremos el layout a algo soluble con estas palabras 
# O agregas más palabras.

# Layout pequeño para demostrar que el código funciona (5x5)
layout_mini = [
    "-----",
    "-#-#-",
    "-----",
    "-#-#-",
    "-----"
]
# Palabras para el mini (todas de 5 o 1 letras)
words_mini = ["CASAS", "PERRO", "GATOS", "LUNES", "AUTOS", "A", "O", "Y"]


# --- 4. EJECUCIÓN ---

if __name__ == "__main__":
    # Cambia layout_mini por layout_15x15 cuando tengas el diccionario completo
    print("--- Configuración ---")
    game = CrosswordModel(layout_mini, words_mini) 
    
    print("Tablero Inicial:")
    game.print_grid()

    solved = game.solve_dfs()

    if solved:
        print("\n¡SOLUCIÓN ENCONTRADA!")
        game.print_grid(game.solution_grid)
        print(f"Total nodos visitados en el árbol: {game.nodes_visited}")
    else:
        print("\nNo se encontró solución (probablemente falten palabras en el diccionario).")