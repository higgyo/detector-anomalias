import numpy as np

class ART1:
    def __init__(self, num_features: int, vigilance_param = 0.9, choice_param = 2.0) -> None:
        """
        Inicializa a rede ART1 com seus devidos parâmetros.

        Args:
            num_features (int): Tamanho do vetor de entrada.
            vigilance_param (float): Parâmetro de vigilância.
            choice_param (float): Parâmetro de escolha.
        """

        self.num_features = num_features
        self.vigilance_param = vigilance_param
        self.choice_param = choice_param

        # Inicializa os pesos dos neurônios (cada índice da lista representa um neurônio)
        self.top_down_weights = []
        self.bottom_up_weights = []

    def process_input(self, input_matrix: np.ndarray, learn = True) -> int:
        """
        Recebe uma matriz de entrada e processa-a através da rede ART1, econtrando o neurônio vencedor e atualizando os pesos.

        Args:
            input_matrix (np.ndarray): Matriz de entrada a ser processada.
            learn (bool): Indica se a rede deve aprender com a entrada processada (atualizar os pesos) ou apenas classificar sem aprender.

        Returns:
            int: Índice do neurônio vencedor ou do neurônio criado.
        """

        # Transforma a matriz de entrada em um vetor
        vector = input_matrix.flatten()

        # Se não houver neurônios, cria um novo e retorna seu índice
        if not self.top_down_weights and learn:
            return self.create_new_category(input_matrix)
        
        # Encontra os neurônios vencedores ordenados por ativação
        winners_ranking = self._find_winners_ranking(vector)

        # Verifica se algum dos vencedores atende ao critério de vigilância
        winner_index = self._find_vigilance_match(winners_ranking, vector)

        # Se houver um vencedor que atenda ao critério de vigilância, atualiza os pesos e retorna o índice do vencedor
        if winner_index is not None:
            if learn:
                self._update_weights(winner_index, vector)

            return winner_index
        
        # Se nenhum vencedor atender ao critério de vigilância, cria um novo neurônio e retorna seu índice
        if learn:
            return self.create_new_category(input_matrix)
        
        return -1
            
    def create_new_category(self, matrix: np.ndarray) -> int:
        """
        Cria um novo neurônio na rede ART1 com base na matriz de entrada fornecida.

        Args:
            matrix (np.ndarray): Matriz de entrada a ser usada para criar o novo neurônio.

        Returns:
            int: Índice do novo neurônio criado.
        """
        
        vector = matrix.flatten()

        new_top_down_weights = vector.copy()
        new_bottom_up_weights = (self.choice_param * new_top_down_weights) / (self.choice_param - 1 + np.sum(new_top_down_weights))

        self.top_down_weights.append(new_top_down_weights)
        self.bottom_up_weights.append(new_bottom_up_weights)

        return len(self.top_down_weights) - 1 
    
    def _find_winners_ranking(self, vector: np.ndarray) -> np.ndarray:
        activations = [self._calculate_activation(vector, weights) for weights in self.bottom_up_weights]
        return np.argsort(activations)[::-1]

    def _calculate_activation(self, vector: np.ndarray, weights: np.ndarray) -> float:
        return np.dot(weights, vector)
    
    def _find_vigilance_match(self, winners_ranking: np.ndarray, vector: np.ndarray) -> int | None:
        for winner_index in winners_ranking:
            if self._check_vigilance(winner_index, vector):
                return winner_index
        return None

    def _check_vigilance(self, winner_index: int, vector: np.ndarray) -> bool:
        prototype = self.top_down_weights[winner_index]

        intersection = np.sum(np.minimum(vector, prototype))
        union = np.sum(np.maximum(vector, prototype))

        if union == 0:
            return False
        
        match_score = intersection / union

        return match_score >= self.vigilance_param

    def _update_weights(self, winner_index: int, vector: np.ndarray) -> None:
        new_top_down_weights = np.minimum(self.top_down_weights[winner_index], vector)
        new_bottom_up_weights = (self.choice_param * new_top_down_weights) / (self.choice_param - 1 + np.sum(new_top_down_weights))

        self.top_down_weights[winner_index] = new_top_down_weights
        self.bottom_up_weights[winner_index] = new_bottom_up_weights