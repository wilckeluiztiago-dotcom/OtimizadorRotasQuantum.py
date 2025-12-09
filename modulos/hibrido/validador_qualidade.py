import numpy as np

class ValidadorQualidade:
    """
    Avalia a qualidade e robustez das rotas encontradas via simulação de Monte Carlo.
    """
    
    def __init__(self):
        pass

    def validar_rota(self, grafo, rota, num_simulacoes=1000):
        """
        Simula a execução da rota sob condições incertas (variação no tráfego).
        
        Args:
            grafo (nx.Graph): Grafo base.
            rota (list): Rota a ser validada.
            num_simulacoes (int): Número de cenários a simular.
            
        Returns:
            dict: Estatísticas da simulação (média, desvio padrão, pior caso).
        """
        custos = []
        
        for _ in range(num_simulacoes):
            custo_cenario = 0
            for i in range(len(rota) - 1):
                u, v = rota[i], rota[i+1]
                if grafo.has_edge(u, v):
                    peso_base = grafo[u][v]['weight']
                    # Adiciona ruído aleatório ao peso (simulando tráfego variável)
                    # Variação de +/- 20%
                    fator_ruido = np.random.uniform(0.8, 1.2)
                    custo_cenario += peso_base * fator_ruido
                else:
                    custo_cenario += 1000
            custos.append(custo_cenario)
            
        return {
            'custo_medio': np.mean(custos),
            'desvio_padrao': np.std(custos),
            'pior_caso': np.max(custos),
            'melhor_caso': np.min(custos)
        }
