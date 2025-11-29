import time
from flask import Flask, render_template, jsonify, request
from solver import resolver_crucigrama

app = Flask(__name__)

# --- CONFIGURACIÓN DEL CRUCIGRAMA "ACTIVIDADES" ---

# 1. El Tablero (Dibujado a mano basado en tu imagen)
# Cada guión '-' es un espacio para una letra.
# Los '#' son espacios vacíos.
# EN app.py

# Plantilla generada desde tu matriz de Python
# '-' = Donde pusiste letras
# '#' = Donde pusiste ""
# En app.py

# EN app.py

DEFAULT_GRID = [
    "###############",      # 0
    "##########-####",      # 1
    "###------#-####",      # 2
    "###-######-####",      # 3
    "###-######-####",      # 4
    "###--------####",      # 5
    "###-#-#########",      # 6
    "###-#-#########",      # 7
    "#####-#########",      # 8
    "####------#####",      # 9
    "#####-#-#######",      # 10
    "#######-#######",      # 11
    "#-------#######",      # 12
    "###############",      # 13
    "###############"       # 14
]

# Lista de palabras (El algoritmo intentará encajarlas donde quepan)
DEFAULT_WORDS = [
    "PINTAR", "ESCRIBIR", "BAILAR", "COCINAR", 
    "NADAR", "PASEAR", "CANTAR", "LEER"
]

# ... (El resto del código app.py sigue igual)
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api/solve', methods=['POST'])
def solve():
    data = request.json
    # Usamos siempre la config por defecto para este demo
    grid = DEFAULT_GRID
    words = DEFAULT_WORDS
    algo_selected = data.get('algorithm', 'dfs')
    
    start_time = time.time()
    
    # Llamamos al solver
    solucion, nodos, trace = resolver_crucigrama(grid, words, algo=algo_selected)
    
    end_time = time.time()
    elapsed_time = round(end_time - start_time, 4)
    
    response = {
        "status": "fail",
        "nodes": nodos,
        "time": elapsed_time,
        "algorithm": algo_selected.upper(),
        "trace": trace
    }

    if solucion:
        response["status"] = "success"
        response["grid"] = solucion
    
    return jsonify(response)

if __name__ == '__main__':
    app.run(debug=True)