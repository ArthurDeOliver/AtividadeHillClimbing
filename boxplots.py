import os
import matplotlib.pyplot as plt

# Percorre todos os arquivos dentro da pasta ./fitness
for filename in os.listdir('./fitness'):
    if filename.endswith('.txt'):
        caminho_arquivo = os.path.join('./fitness', filename)

        # Lê o histórico de fitness de cada arquivo
        with open(caminho_arquivo, 'r', encoding='utf-8') as arquivo:
            historico = [int(linha.strip()) for linha in arquivo if linha.strip()]
            
        # Gera o gráfico boxplot para o histórico carregado
        plt.figure(figsize=(6, 4))
        plt.boxplot(historico, labels=[filename])
        plt.title(f'Boxplot do Histórico de Fitness - {filename}')
        plt.ylabel('Fitness')

        # Garante a existência da pasta ./boxplots
        os.makedirs('./boxplots', exist_ok=True)

        # Salva o gráfico gerado como imagem PNG
        plt.savefig(f'./boxplots/boxplot_{filename}.png')
        plt.close()
