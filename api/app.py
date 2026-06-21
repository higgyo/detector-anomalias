import os
import numpy as np
from fastapi import FastAPI
from fastapi.responses import HTMLResponse, FileResponse
from pydantic import BaseModel
from typing import List
from infrastructure.network_service import NetworkService

app = FastAPI()

# Carrega o service que controla a rede ART1 (singleton)
network = NetworkService()

# Validação de dados de entrada com Pydantic
class PartRequest(BaseModel):
    matrix: List[List[int]]
    vigilance_param: float

@app.get("/")
async def index():
    """Serve a página principal de interface."""

    return FileResponse(os.path.join(os.path.dirname(__file__), "index.html"))

@app.post("/processar", response_class=HTMLResponse)
async def process(req: PartRequest):
    """Processa a peça e retorna um pedaço de HTML para o HTMX injetar na tela."""

    matrix_np = np.array(req.matrix)

    network.update_vigilance(req.vigilance_param)
    
    category = network.process_input(matrix_np)
    
    if category == -1:
        return "<div class='text-red-600 font-bold'>Aviso: Peça vazia ignorada.</div>"
    
    # HATEOAS: Retornamos a apresentação visual diretamente do backend
    return f"""
        <div class="p-4 bg-blue-50 border border-blue-200 rounded text-gray-800">
            <p class="text-lg">Decisão da Rede: <strong class="text-blue-700">Categoria {category}</strong></p>
            <p class="text-sm mt-2 text-gray-600">Total de Categorias na Memória: {len(network.get_categories())}</p>
        </div>
    """

@app.post("/reset", response_class=HTMLResponse)
async def reset():
    """Apaga a memória da rede."""
    
    network.reset_network()
    
    return "<div class='text-green-600 font-bold p-4 bg-green-50 rounded'>Memória da rede apagada com sucesso!</div>"