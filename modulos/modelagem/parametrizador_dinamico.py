import networkx as nx

class ParametrizadorDinamico:
    """
    Ajusta parâmetros do grafo em tempo real baseado em condições de tráfego.
    """
    
    def __init__(self):
        pass

    def atualizar_pesos_trafego(self, grafo, dados_trafego):
        """
        Atualiza os pesos das arestas do grafo com base em multiplicadores de tráfego.
        
        Args:
            grafo (nx.Graph): Grafo atual.
            dados_trafego (dict): Dicionário {(u, v): fator_trafego} onde fator > 1 indica congestionamento.
            
        Returns:
            nx.Graph: Grafo atualizado.
        """
        grafo_atualizado = grafo.copy()
        
        for (u, v), fator in dados_trafego.items():
            if grafo_atualizado.has_edge(u, v):
                # Peso original (distância) * fator de tráfego
                peso_base = grafo_atualizado[u][v].get('weight', 1.0)
                novo_peso = peso_base * fator
                
                grafo_atualizado[u][v]['weight'] = novo_peso
                grafo_atualizado[u][v]['trafego'] = fator
                
        return grafo_atualizado
