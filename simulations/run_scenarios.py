from core.art1 import ART1
import data.patterns as patterns

# Simulação de cenários para treinamento e detecção de anomalias usando ART1

# Cenário 1: Treinamento com vigilância alta (vigilance_param = 0.9)

print("=== CENÁRIO 1: TREINAMENTO COM VIGILÂNCIA ALTA ===", end="\n\n")

high_vigilance_training = ART1(num_features=25, vigilance_param=0.9)

c1 = high_vigilance_training.process_input(patterns.CRUZ_PERFEITA)
c2 = high_vigilance_training.process_input(patterns.QUADRADO_PERFEITO)

print(f"Entrada: CRUZ_PERFEITA, Categoria: {c1}")
print(f"Entrada: QUADRADO_PERFEITO, Categoria: {c2}", end="\n\n")

dp1 = high_vigilance_training.process_input(patterns.CRUZ_IMPERFEITA)
dp2 = high_vigilance_training.process_input(patterns.QUADRADO_IMPERFEITO)

if dp1 not in [c1, c2]:
    print(f"CRUZ_IMPERFEITA é classificada em nova categoria: {dp1}.")
    print(f"Anomalia detectada para CRUZ_IMPERFEITA corretamente.")
    print(f"A estabilidade da categoria para CRUZ_PERFEITA é mantida: {c1}.", end="\n\n")

if dp2 not in [c1, c2]:
    print(f"QUADRADO_IMPERFEITO é classificada em nova categoria: {dp2}.")
    print(f"Anomalia detectada para QUADRADO_IMPERFEITO corretamente.")
    print(f"A estabilidade da categoria para QUADRADO_PERFEITO é mantida: {c2}.", end="\n\n")

if dp1 == c1:
    print(f"CRUZ_IMPERFEITA é classificada na mesma categoria que CRUZ_PERFEITA: {dp1}.")
    print(f"Anomalia não detectada para CRUZ_IMPERFEITA.")
    print(f"A estabilidade da categoria CRUZ_PERFEITA foi comprometida: {c1}.", end="\n\n")

if dp1 == c2:
    print(f"CRUZ_IMPERFEITA é classificada na mesma categoria que QUADRADO_PERFEITO: {dp1}.")
    print(f"Anomalia não detectada para CRUZ_IMPERFEITA.")
    print(f"A estabilidade da categoria QUADRADO_PERFEITO foi comprometida: {c2}.", end="\n\n")

if dp2 == c1:
    print(f"QUADRADO_IMPERFEITO é classificada na mesma categoria que CRUZ_PERFEITA: {dp2}.")
    print(f"Anomalia não detectada para QUADRADO_IMPERFEITO.")
    print(f"A estabilidade da categoria CRUZ_PERFEITA foi comprometida: {c1}.", end="\n\n")

if dp2 == c2:
    print(f"QUADRADO_IMPERFEITO é classificada na mesma categoria que QUADRADO_PERFEITO: {dp2}.")
    print(f"Anomalia não detectada para QUADRADO_IMPERFEITO.")
    print(f"A estabilidade da categoria QUADRADO_PERFEITO foi comprometida: {c2}.", end="\n\n")

# Cenário 2: Treinamento com vigilância baixa (vigilance_param = 0.3)

print("=== CENÁRIO 2: TREINAMENTO COM VIGILÂNCIA BAIXA ===", end="\n\n")

low_vigilance_training = ART1(num_features=25, vigilance_param=0.3)

n1 = low_vigilance_training.process_input(patterns.CRUZ_PERFEITA)
n2 = low_vigilance_training.process_input(patterns.QUADRADO_PERFEITO)

print(f"Entrada: CRUZ_PERFEITA, Categoria: {n1}")
print(f"Entrada: QUADRADO_PERFEITO, Categoria: {n2}", end="\n\n")

dp1 = low_vigilance_training.process_input(patterns.CRUZ_IMPERFEITA)
dp2 = low_vigilance_training.process_input(patterns.QUADRADO_IMPERFEITO)

if dp1 not in [n1, n2]:
    print(f"CRUZ_IMPERFEITA é classificada em nova categoria: {dp1}.")
    print(f"Anomalia detectada para CRUZ_IMPERFEITA corretamente.")
    print(f"A estabilidade da categoria para CRUZ_PERFEITA é mantida: {n1}.", end="\n\n")

if dp2 not in [n1, n2]:
    print(f"QUADRADO_IMPERFEITO é classificada em nova categoria: {dp2}.")
    print(f"Anomalia detectada para QUADRADO_IMPERFEITO corretamente.")
    print(f"A estabilidade da categoria para QUADRADO_PERFEITO é mantida: {n2}.", end="\n\n")

if dp1 == n1:
    print(f"CRUZ_IMPERFEITA é classificada na mesma categoria que CRUZ_PERFEITA: {dp1}.")
    print(f"Anomalia não detectada para CRUZ_IMPERFEITA.")
    print(f"A estabilidade da categoria CRUZ_PERFEITA foi comprometida: {n1}.", end="\n\n")

if dp1 == n2:
    print(f"CRUZ_IMPERFEITA é classificada na mesma categoria que QUADRADO_PERFEITO: {dp1}.")
    print(f"Anomalia não detectada para CRUZ_IMPERFEITA.")
    print(f"A estabilidade da categoria QUADRADO_PERFEITO foi comprometida: {n2}.", end="\n\n")

if dp2 == n1:
    print(f"QUADRADO_IMPERFEITO é classificada na mesma categoria que CRUZ_PERFEITA: {dp2}.")
    print(f"Anomalia não detectada para QUADRADO_IMPERFEITO.")
    print(f"A estabilidade da categoria CRUZ_PERFEITA foi comprometida: {n1}.", end="\n\n")

if dp2 == n2:
    print(f"QUADRADO_IMPERFEITO é classificada na mesma categoria que QUADRADO_PERFEITO: {dp2}.")
    print(f"Anomalia não detectada para QUADRADO_IMPERFEITO.")
    print(f"A estabilidade da categoria QUADRADO_PERFEITO foi comprometida: {n2}.", end="\n\n")

