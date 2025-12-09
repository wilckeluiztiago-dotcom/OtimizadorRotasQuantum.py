import time
import random

class AtualizadorTempoReal:
    """
    Simula o recebimento de dados de tráfego em tempo real.
    """
    
    def __init__(self):
        pass

    def obter_atualizacoes_trafego(self, grafo):
        """
        Gera atualizações de tráfego simuladas para as arestas do grafo.
        
        Returns:
            dict: {(u, v): fator_trafego}
        """
        atualizacoes = {}
        for u, v in grafo.edges:
            # 10% de chance de mudar o tráfego
            if random.random() < 0.1:
                # Fator entre 1.0 (normal) e 3.0 (congestionado)
                fator = random.uniform(1.0, 3.0)
                atualizacoes[(u, v)] = fator
                
        return atualizacoes
