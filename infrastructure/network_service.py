from core.art1 import ART1
from typing import Tuple
import numpy as np

class NetworkService:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)

        return cls._instance

    def __init__(self):
        if hasattr(self, '_initialized'):
            return
        self._initialized = True
        self.network = ART1(num_features=25, vigilance_param=0.9)

    def train_network(self, input_matrix: np.ndarray) -> None:
        self.network.process_input(input_matrix, learn=True)

    def create_category(self, input_matrix: np.ndarray) -> int:
        return self.network.create_new_category(input_matrix)

    def process_input(self, input_matrix: np.ndarray) -> Tuple[bool, str | None]:
        category_index = self.network.process_input(input_matrix, False)

        if category_index != -1:
            return True, f"Categoria {category_index}"
        
        return False, None
    
    def get_categories(self) -> list:
        return self.network.top_down_weights

    def reset_network(self) -> None:
        self.network = ART1(num_features=25, vigilance_param=self.network.vigilance_param)

    def update_vigilance(self, new_vigilance: float) -> None:
        self.network.vigilance_param = new_vigilance