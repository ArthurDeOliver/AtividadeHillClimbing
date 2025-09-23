import copy
import random

def gerar_vizinhos_knapsack(solucao, n_vizinhos=10):
    """
    Cria soluções vizinhas para o problema da mochila (Knapsack).
    Estratégia: inverter aleatoriamente um bit da solução.

    Args:
        solucao (list): vetor binário que representa a solução atual
        n_vizinhos (int): número de vizinhos a serem criados

    Returns:
        list: lista de soluções vizinhas
    """
    vizinhos = []
    n_itens = len(solucao)

    # Lista para armazenar posições já modificadas
    sorted_pos = []

    for i in range(n_vizinhos):
        # Escolhe uma posição aleatória do vetor para inverter
        pos = random.randint(0, n_itens - 1)
        if pos in sorted_pos:
            continue

        # Copia a solução atual e faz o "flip" do bit escolhido
        vizinho = solucao.copy()
        vizinho[pos] = 1 - vizinho[pos]  # 0 vira 1, 1 vira 0

        # Armazena o vizinho e registra a posição alterada
        vizinhos.append(vizinho)
        sorted_pos.append(pos)

    return vizinhos
