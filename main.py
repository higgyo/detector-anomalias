import uvicorn
from infrastructure.network_service import NetworkService
from data.patterns import CRUZ_PERFEITA, QUADRADO_PERFEITO

def main():
    # Inicializa o serviço de rede e "pré-treina" com padrões conhecidos
    network = NetworkService()

    network.create_category(CRUZ_PERFEITA)
    network.create_category(QUADRADO_PERFEITO)

    uvicorn.run("api.app:app")

if __name__ == "__main__":
    main()
