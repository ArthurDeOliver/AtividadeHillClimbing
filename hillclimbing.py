import copy
import os
import random

class HillClimbing:
    def __init__(self, funcao_fitness, gerar_vizinhos, maximizar=True):
        """
        Constrói o objeto responsável por rodar o algoritmo Hill Climbing.

        Args:
            funcao_fitness (function): função que mede a qualidade de uma solução
            gerar_vizinhos (function): função que gera soluções vizinhas
            maximizar (bool): True para maximizar, False para minimizar
        """
        self.funcao_fitness = funcao_fitness
        self.gerar_vizinhos = gerar_vizinhos
        self.maximizar = maximizar
        self.historico = []

    def executar(self, solucao_inicial, max_iteracoes=1000, verbose=False):
        """
        Executa o algoritmo Hill Climbing a partir de uma solução inicial.

        Args:
            solucao_inicial (list): vetor inicial de solução
            max_iteracoes (int): limite máximo de iterações
            verbose (bool): se True, mostra os passos no console

        Returns:
            tuple: (melhor_solucao, melhor_fitness, historico)
        """
        solucao_atual = copy.deepcopy(solucao_inicial)
        fitness_atual = self.funcao_fitness(solucao_atual)

        # Histórico começa com a solução inicial
        self.historico = [fitness_atual]
        iteracao = 0
        melhorias = 0

        if verbose:
            print(f"Iteração {iteracao}: Fitness = {fitness_atual:.4f}")

        while iteracao < max_iteracoes:
            iteracao += 1

            # Gera vizinhos da solução atual
            vizinhos = self.gerar_vizinhos(solucao_atual)

            # Busca o vizinho de melhor desempenho
            melhor_vizinho = None
            melhor_fitness_vizinho = fitness_atual

            for vizinho in vizinhos:
                fitness_vizinho = self.funcao_fitness(vizinho)

                # Define se o vizinho é melhor (dependendo se é max ou min)
                eh_melhor = (
                    fitness_vizinho > melhor_fitness_vizinho
                    if self.maximizar
                    else fitness_vizinho < melhor_fitness_vizinho
                )

                if eh_melhor:
                    melhor_vizinho = vizinho
                    melhor_fitness_vizinho = fitness_vizinho

            # Atualiza se encontrou solução melhor
            if melhor_vizinho is not None:
                solucao_atual = copy.deepcopy(melhor_vizinho)
                fitness_atual = melhor_fitness_vizinho
                melhorias += 1

                if verbose:
                    print(f"Iteração {iteracao}: Fitness = {fitness_atual:.4f}")
            else:
                # Nenhum vizinho foi melhor, encerra
                if verbose:
                    print(f"Convergiu na iteração {iteracao}")
                break

            self.historico.append(fitness_atual)

        if verbose:
            print(f"Melhorias realizadas: {melhorias}")
            print(f"Fitness final: {fitness_atual:.4f}")

        return solucao_atual, fitness_atual, self.historico


if __name__ == "__main__":
    import knapsack

    # Dimensão do problema (quantidade de itens)
    DIM = 20
    MAX_ITERACOES = 200

    # Cria solução inicial aleatória
    solucao_inicial = [int(random.random() > 0.8) for _ in range(DIM)]
    media_solucao = 0
    calculo_solucao = 0

    # Executa várias rodadas para calcular média de resultados
    for i in range(30):
        hill_climbing = HillClimbing(
            funcao_fitness=lambda sol: knapsack.knapsack(sol, dim=DIM)[0],  # maximiza valor
            gerar_vizinhos=knapsack.gerar_vizinhos_knapsack,
            maximizar=True,
        )

        melhor_solucao, melhor_fitness, historico = hill_climbing.executar(
            solucao_inicial, max_iteracoes=MAX_ITERACOES, verbose=True
        )
        calculo_solucao += melhor_fitness

    print("\n=== RESULTADOS FINAIS ===")
    print(f"Solução inicial: {solucao_inicial}")
    print(f"Melhor solução: {melhor_solucao}")
    print(f"Melhor valor total: {melhor_fitness}")
    peso_total = knapsack.knapsack(melhor_solucao, dim=DIM)[1]
    print(f"Peso total da melhor solução: {peso_total}")
    print("\nHistórico de fitness ao longo das iterações:")
    print(historico)

    os.makedirs('./fitness', exist_ok=True)
    with open('./fitness/hillclimbing.txt', "w") as file:
        for valor in historico:
            file.write(f"{valor}\n")

    media_solucao = calculo_solucao / 30
    print(f'Média: {media_solucao}')
