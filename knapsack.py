def _knapsack_constants(dim):
    """
    Retorna valores fixos para a instância do problema Knapsack.
    Contém os ganhos, pesos e a capacidade máxima da mochila.
    """
    GANHOS = []
    PESOS = []
    CAPACIDADE_MAXIMA = 0

    if dim == 20:
        GANHOS = [92, 4, 43, 83, 84, 68, 92, 82, 6, 44,
                  32, 18, 56, 83, 25, 96, 70, 48, 14, 58]
        PESOS = [44, 46, 90, 72, 91, 40, 75, 35, 8, 54,
                 78, 40, 77, 15, 61, 17, 75, 29, 75, 63]
        CAPACIDADE_MAXIMA = 878

    return GANHOS, PESOS, CAPACIDADE_MAXIMA


def knapsack(solution, dim=20):
    """
    Avalia uma solução candidata para o problema da mochila.

    Args:
        solution (list): vetor binário que indica itens escolhidos (1) ou não (0)
        dim (int): quantidade de itens (default=20)

    Returns:
        tuple: (ganho_total, peso_total, valido)
    """

    assert len(solution) == dim, "A solução deve ter exatamente 20 itens."

    # Recupera constantes do problema
    GANHOS, PESOS, CAPACIDADE_MAXIMA = _knapsack_constants(dim)

    # Calcula valores acumulados da seleção
    ganho_total = 0
    peso_total = 0

    for i in range(len(solution)):
        if solution[i] == 1:  # Item selecionado
            ganho_total += GANHOS[i]
            peso_total += PESOS[i]

    # Verifica restrição de capacidade
    eh_valido = peso_total <= CAPACIDADE_MAXIMA
    if not eh_valido:
        ganho_total = 0

    return ganho_total, peso_total, eh_valido


def test_knapsack():
    """
    Executa exemplos de uso da função knapsack para validação.
    """
    print("=== EXEMPLOS DE USO ===\n")

    selecao1 = [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0]
    valor, peso, valido = knapsack(selecao1)
    print(f"Seleção: {selecao1}")
    print(f"Valor: {valor}, Peso: {peso}, Válido: {valido}\n")

    selecao2 = [0, 1, 0, 0, 1, 0, 1, 0, 0, 0,
                0, 1, 0, 0, 1, 0, 1, 0, 0, 0]
    valor, peso, valido = knapsack(selecao2)
    print(f"Seleção: {selecao2}")
    print(f"Valor: {valor}, Peso: {peso}, Válido: {valido}\n")

    selecao3 = [1] * 20
    valor, peso, valido = knapsack(selecao3)
    print(f"Seleção: {selecao3}")
    print(f"Valor: {valor}, Peso: {peso}, Válido: {valido}\n")

    print("=== INFORMAÇÕES DOS ITENS ===")
    ganhos, pesos, _ = _knapsack_constants(20)
    print("Item | Valor | Peso | Razão Valor/Peso")
    print("-" * 35)
    for i in range(20):
        razao = ganhos[i] / pesos[i]
        print(f"{i:4d} | {ganhos[i]:5d} | {pesos[i]:4d} | {razao:.3f}")

    print("\nCapacidade máxima da mochila: 878")


if __name__ == "__main__":
    test_knapsack()
