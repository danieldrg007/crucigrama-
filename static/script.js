// static/script.js

// 1. EL DISEÑO DEL TABLERO (15x15)
const initialLayout = [
    "###############",      // 0
    "##########-####",      // 1
    "###------#-####",      // 2
    "###-######-####",      // 3
    "###-######-####",      // 4
    "###--------####",      // 5
    "###-#-#########",      // 6
    "###-#-#########",      // 7
    "#####-#########",      // 8
    "####------#####",      // 9
    "#####-#-#######",      // 10
    "#######-#######",      // 11
    "#-------#######",      // 12
    "###############",      // 13
    "###############"       // 14
];

const boardDiv = document.getElementById('board');

// 2. FUNCIÓN PARA DIBUJAR
function drawBoard(grid) {
    boardDiv.innerHTML = '';
    boardDiv.style.gridTemplateColumns = `repeat(${grid[0].length}, 1fr)`;
    
    grid.forEach(row => {
        const rowData = typeof row === 'string' ? row.split('') : row;
        
        rowData.forEach(cell => {
            const div = document.createElement('div');
            
            if (cell === '#') {
                div.className = 'cell black';
            } 
            else if (cell !== '-' && /^[A-ZÑ]$/.test(cell)) { 
                div.className = 'cell solved'; 
                div.innerText = cell;
            } 
            else {
                div.className = 'cell';
                div.innerText = '';
            }
            boardDiv.appendChild(div);
        });
    });
}

// 3. FUNCIÓN PARA LIMPIAR TODO
function resetBoard() {
    drawBoard(initialLayout);
    
    const statusBadge = document.getElementById('status-badge');
    if(statusBadge) {
        statusBadge.innerText = "Esperando";
        statusBadge.className = "status-badge";
    }
    
    document.getElementById('algo-used').innerText = "-";
    document.getElementById('time-taken').innerText = "0.0000 s";
    document.getElementById('nodes-visited').innerText = "0";
    
    const logDiv = document.getElementById('execution-log');
    if(logDiv) {
        logDiv.innerHTML = '<div class="log-entry">> Esperando ejecución...</div>';
    }
}

// 4. EVENT LISTENER DEL SELECT
const algoSelect = document.getElementById('algo-select');
if(algoSelect){
    algoSelect.addEventListener('change', () => {
        resetBoard();
    });
}

// 5. FUNCIÓN PRINCIPAL (RESOLVER)
async function solveGame() {
    resetBoard();
    
    const statusBadge = document.getElementById('status-badge');
    statusBadge.innerText = "Calculando...";
    statusBadge.className = "status-badge loading";
    
    const selectedAlgo = document.getElementById('algo-select').value;

    try {
        const response = await fetch('/api/solve', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({
                grid: initialLayout,
                algorithm: selectedAlgo
            })
        });

        const data = await response.json();
        
        // Logs
        const logDiv = document.getElementById('execution-log');
        logDiv.innerHTML = ''; 
        
        if (data.trace && data.trace.length > 0) {
            data.trace.forEach(step => {
                const p = document.createElement('div');
                p.className = 'log-entry';
                p.innerText = step;
                logDiv.appendChild(p);
            });
        } else {
            logDiv.innerHTML = '<div class="log-entry">No se generó historial.</div>';
        }
        logDiv.scrollTop = logDiv.scrollHeight;

        // Métricas
        document.getElementById('algo-used').innerText = data.algorithm;
        document.getElementById('time-taken').innerText = data.time + " s";
        document.getElementById('nodes-visited').innerText = data.nodes;

        if (data.status === 'success') {
            drawBoard(data.grid);
            statusBadge.innerText = "Completado";
            statusBadge.className = "status-badge success";
        } else {
            statusBadge.innerText = "Sin Solución";
            statusBadge.className = "status-badge fail";
        }
    } catch (error) {
        console.error(error);
        statusBadge.innerText = "Error Conexión";
        statusBadge.className = "status-badge fail";
    }
}

// 6. INICIALIZAR
document.addEventListener('DOMContentLoaded', () => {
    drawBoard(initialLayout);
});