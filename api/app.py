import os
import random
import numpy as np
from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel
from typing import List
from infrastructure.network_service import NetworkService

app = FastAPI()

# Carrega o service que controla a rede ART1 (singleton)
network = NetworkService()


# ── Modelos de entrada ──────────────────────────────────────────────

class MatrixRequest(BaseModel):
    matrix: List[List[int]]

class VigilanceRequest(BaseModel):
    value: float


# ── Página principal ────────────────────────────────────────────────

@app.get("/")
async def index():
    """Serve a página principal de interface."""
    return FileResponse(os.path.join(os.path.dirname(__file__), "index.html"))


# ── API JSON ────────────────────────────────────────────────────────

@app.get("/api/categories")
async def get_categories():
    """Retorna todas as categorias como matrizes 5×5."""
    categories = network.get_categories()
    result = []
    for i, cat in enumerate(categories):
        matrix = cat.reshape(5, 5).astype(int).tolist()
        result.append({"index": i, "matrix": matrix})
    return {"categories": result}


@app.get("/api/vigilance")
async def get_vigilance():
    """Retorna o valor atual do parâmetro de vigilância."""
    return {"value": network.network.vigilance_param}


@app.put("/api/vigilance")
async def update_vigilance(req: VigilanceRequest):
    """Atualiza o parâmetro de vigilância da rede."""
    clamped = max(0.01, min(1.0, req.value))
    network.update_vigilance(clamped)
    return {"value": network.network.vigilance_param}


@app.post("/api/train")
async def train(req: MatrixRequest):
    """Treina a rede com a peça fornecida (learn=True)."""
    matrix_np = np.array(req.matrix)
    network.train_network(matrix_np)
    categories = network.get_categories()
    return {"message": "Treinamento concluído", "total_categories": len(categories)}


@app.post("/api/classify")
async def classify(req: MatrixRequest):
    """Classifica a peça sem aprender. Retorna se foi aceita e a categoria."""
    matrix_np = np.array(req.matrix)
    accepted, category_name = network.process_input(matrix_np)
    return {"accepted": accepted, "category": category_name}


@app.post("/api/create-category")
async def create_category(req: MatrixRequest):
    """Cria uma nova categoria diretamente (sem treinamento iterativo)."""
    matrix_np = np.array(req.matrix)
    idx = network.create_category(matrix_np)
    return {
        "index": idx,
        "total_categories": len(network.get_categories()),
        "message": f"Categoria {idx} criada com sucesso",
    }


@app.post("/api/reset")
async def reset():
    """Apaga toda a memória da rede."""
    network.reset_network()
    return {"message": "Memória da rede apagada com sucesso"}


@app.get("/api/random-piece")
async def random_piece():
    """Gera uma peça aleatória baseada em uma categoria existente, com possíveis mutações."""
    categories = network.get_categories()

    if not categories:
        matrix = np.random.randint(0, 2, (5, 5)).tolist()
        return {"matrix": matrix, "base_category": None}

    idx = random.randint(0, len(categories) - 1)
    base = categories[idx].copy().astype(int)

    # Decide nível de mutação:
    #   60% → peça perfeita (0 mutações)
    #   25% → defeito leve (1 mutação)
    #   15% → defeito grave (2-4 mutações)
    roll = random.random()
    if roll < 0.60:
        num_mutations = 0
    elif roll < 0.85:
        num_mutations = 1
    else:
        num_mutations = random.randint(2, 4)

    positions = random.sample(range(25), min(num_mutations, 25))
    for pos in positions:
        base[pos] = 1 - base[pos]

    matrix = base.reshape(5, 5).tolist()
    return {"matrix": matrix, "base_category": int(idx)}