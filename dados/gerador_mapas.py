import networkx as nx
import numpy as np
from config.configuracao import Configuracao

class GeradorMapas:
    """
    Classe utilitária para gerar mapas de cidades sintéticos para testes.
    """
    
    def __init__(self):
        self.config = Configuracao()

    def gerar_mapa_aleatorio(self, num_nos=None):
        """
        Gera um grafo aleatório representando uma cidade.
        Os nós são locais de entrega e as arestas são ruas.
        
        Args:
            num_nos (int): Número de locais de entrega.
            
        Returns:
            nx.Graph: Grafo NetworkX com posições e pesos.
        """
        if num_nos is None:
            num_nos = self.config.NUMERO_NOS_PADRAO
            
        # Gerar posições aleatórias em um grid 10x10
        posicoes = {i: (np.random.uniform(0, 10), np.random.uniform(0, 10)) 
                   for i in range(num_nos)}
        
        grafo = nx.Graph()
        
        # Adicionar nós com suas posições
        for i, pos in posicoes.items():
            grafo.add_node(i, pos=pos)
            
        # Conectar nós baseados na distância (simulando ruas)
        for i in range(num_nos):
            for j in range(i + 1, num_nos):
                dist = np.linalg.norm(np.array(posicoes[i]) - np.array(posicoes[j]))
                # Conecta se estiver dentro do raio ou com uma pequena probabilidade extra
                # para garantir conectividade (ou usamos uma MST depois)
                if dist <= self.config.RAIO_CONEXAO or np.random.random() < 0.1:
                    # Peso base é a distância euclidiana
                    grafo.add_edge(i, j, weight=dist, trafego=1.0)
                    
        # Garantir que o grafo é conexo
        if not nx.is_connected(grafo):
            # Se não for conexo, adiciona arestas para conectar componentes
            componentes = list(nx.connected_components(grafo))
            for k in range(len(componentes) - 1):
                # Conecta um nó do componente atual a um nó do próximo
                u = list(componentes[k])[0]
                v = list(componentes[k+1])[0]
                dist = np.linalg.norm(np.array(posicoes[u]) - np.array(posicoes[v]))
                grafo.add_edge(u, v, weight=dist, trafego=1.0)
                
        return grafo
