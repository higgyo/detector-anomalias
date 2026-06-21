import numpy as np

# Peças perfeitas (para treinamento)

CRUZ_PERFEITA = np.array([
    [0, 0, 1, 0, 0],
    [0, 0, 1, 0, 0],
    [1, 1, 1, 1, 1],
    [0, 0, 1, 0, 0],
    [0, 0, 1, 0, 0]
])

QUADRADO_PERFEITO = np.array([
    [1, 1, 1, 1, 1],
    [1, 0, 0, 0, 1],
    [1, 0, 0, 0, 1],
    [1, 0, 0, 0, 1],
    [1, 1, 1, 1, 1]
])

# Peças imperfeitas (para teste)

CRUZ_IMPERFEITA = np.array([
    [0, 0, 1, 0, 0],
    [0, 1, 1, 0, 0], 
    [1, 1, 0, 1, 1], 
    [0, 0, 1, 0, 0],
    [0, 0, 1, 0, 0]
])

QUADRADO_IMPERFEITO = np.array([
    [1, 1, 1, 1, 1],
    [1, 0, 0, 0, 1],
    [1, 0, 0, 0, 0], 
    [1, 0, 0, 0, 1],
    [1, 1, 1, 1, 1]
])