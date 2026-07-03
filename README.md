# Detector de Anomalias (ART1 Neural Network)

Um projeto desenvolvido em **Python** que implementa uma rede neural **ART1** (Adaptive Resonance Theory 1) para a classificação de matrizes binárias e detecção de anomalias (defeitos). A aplicação disponibiliza uma interface web e uma API RESTful utilizando **FastAPI**.

## 📌 Funcionalidades

- **Implementação do algoritmo ART1**: Uma rede neural não-supervisionada capaz de agrupar padrões binários.
- **Detecção de Anomalias**: A rede classifica novas peças com base no seu aprendizado, identificando possíveis defeitos (mutações) de acordo com o parâmetro de vigilância estipulado.
- **Gerenciamento em Tempo Real**:
  - Ajuste do parâmetro de vigilância dinamicamente.
  - Treinamento iterativo de novas categorias.
  - Reset total da memória da rede.
  - Criação de categorias de forma direta.
- **Simulação**: Geração de peças aleatórias baseadas nas categorias existentes (com diferentes graus de defeitos) para testar a robustez do sistema.

## 🛠️ Tecnologias Utilizadas

- **Linguagem**: Python 3.12+
- **Backend/API**: FastAPI & Uvicorn
- **Validação de Dados**: Pydantic
- **Processamento Matemático**: NumPy
- **Gerenciamento de Pacotes**: [uv](https://github.com/astral-sh/uv)

## 📁 Estrutura do Projeto

- `/core`: Contém a lógica e implementação matemática da rede neural ART1.
- `/api`: Contém os endpoints do FastAPI e a interface frontend simples (`index.html`).
- `/infrastructure`: Serviços que atuam na camada intermediária, como o controle de rede via Singleton (`network_service.py`).
- `/simulations`: Scripts de testes e cenários simulados.
- `main.py`: Ponto de entrada da aplicação que inicia o servidor Uvicorn.

## 🚀 Como Executar Localmente

### 1. Pré-requisitos

Certifique-se de ter o **Python 3.12+** instalado na sua máquina, assim como o gerenciador de pacotes **uv**.

### 2. Configuração do Ambiente e Instalação

Como o projeto utiliza o `uv` para gerenciamento de dependências, você pode criar o ambiente virtual (`.venv`) e instalar todos os pacotes necessários com um único comando:

```powershell
uv sync
```

Em seguida, ative o ambiente virtual:

```powershell
# Windows PowerShell
.venv\Scripts\Activate.ps1
```

*(No Linux/macOS utilize `source .venv/bin/activate`)*

### 3. Execução da Aplicação

Com o ambiente ativado, inicie o servidor rodando o arquivo principal:

```powershell
python main.py
```

> **Dica**: Se preferir, você pode rodar a aplicação diretamente pelo `uv` sem ativar o ambiente virtual antes, executando: `uv run main.py`

*(A aplicação ficará disponível em `http://localhost:8000`)*

## 🌐 Endpoints da API (Visão Geral)

| Método | Rota | Descrição |
| -------- | ------ | ------------- |
| `GET` | `/` | Retorna a interface web principal. |
| `GET` | `/api/categories` | Retorna todas as categorias memorizadas (matrizes 5x5). |
| `POST` | `/api/train` | Treina a rede com uma nova matriz fornecida (aprende). |
| `POST` | `/api/classify` | Tenta classificar uma matriz. Retorna se foi aceita e qual a categoria, mas não altera os pesos. |
| `POST` | `/api/create-category` | Força a criação de uma categoria, sem o processo normal de iteração. |
| `GET` | `/api/vigilance` | Retorna o valor atual da vigilância (0.01 a 1.0). |
| `PUT` | `/api/vigilance` | Atualiza o valor do parâmetro de vigilância. |
| `GET` | `/api/random-piece` | Gera e retorna uma matriz simulada (pode conter mutações para testar anomalias). |
| `POST` | `/api/reset` | Apaga toda a memória da rede. |

## 🎓 Sobre a Rede ART1

A **Adaptive Resonance Theory** (ART) lida com o "Dilema da Estabilidade-Plasticidade". A arquitetura ART1 foi projetada exclusivamente para lidar com entradas binárias. O **parâmetro de vigilância** determina a tolerância a variações:

- **Vigilância alta** (ex: 0.9): A rede exige que a peça seja quase idêntica à categoria para ser classificada. Caso contrário, criará uma nova categoria.
- **Vigilância baixa**: A rede aceitará mais anomalias e variações dentro de uma mesma categoria.
