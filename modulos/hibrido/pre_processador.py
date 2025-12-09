from sklearn.cluster import KMeans
import networkx as nx
import numpy as np

class PreProcessador:
    """
    Reduz a dimensionalidade do problema usando clustering (K-Means)
    para dividir grandes mapas em sub-regiões tratáveis por computadores quânticos NISQ.
    """
    
    def __init__(self):
        pass

    def clusterizar_grafo(self, grafo, n_clusters):
        """
        Divide o grafo em subgrafos menores usando K-Means nas coordenadas geográficas.
        
        Args:
            grafo (nx.Graph): Grafo original.
            n_clusters (int): Número de clusters desejados.
            
        Returns:
            dict: Dicionário {id_cluster: subgrafo_nx}.
        """
        # Extrair coordenadas dos nós
        nos = list(grafo.nodes)
        posicoes = np.array([grafo.nodes[n]['pos'] for n in nos])
        
        # Aplicar K-Means
        kmeans = KMeans(n_clusters=n_clusters, random_state=42)
        labels = kmeans.fit_predict(posicoes)
        
        # Criar subgrafos
        subgrafos = {}
        for i in range(n_clusters):
            nos_cluster = [nos[j] for j in range(len(nos)) if labels[j] == i]
            subgrafo = grafo.subgraph(nos_cluster).copy()
            subgrafos[i] = subgrafo
            
        return subgrafos
