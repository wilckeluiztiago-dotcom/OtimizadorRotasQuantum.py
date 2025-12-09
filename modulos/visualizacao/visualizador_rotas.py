import matplotlib.pyplot as plt
import networkx as nx
from mpl_toolkits.mplot3d import Axes3D

class VisualizadorRotas3D:
    """
    Visualização interativa de rotas ótimas em 3D (ou 2D com projeção).
    """
    
    def __init__(self):
        pass

    def plotar_rota(self, grafo, rota, nome_arquivo=None):
        """
        Plota o grafo e a rota encontrada.
        
        Args:
            grafo (nx.Graph): Grafo da cidade.
            rota (list): Lista de nós na ordem de visita.
            nome_arquivo (str): Caminho para salvar a imagem.
        """
        pos = nx.get_node_attributes(grafo, 'pos')
        
        plt.figure(figsize=(10, 8))
        
        # Desenhar todos os nós e arestas
        nx.draw_networkx_nodes(grafo, pos, node_color='lightblue', node_size=500)
        nx.draw_networkx_edges(grafo, pos, alpha=0.2)
        nx.draw_networkx_labels(grafo, pos)
        
        # Desenhar a rota ótima
        arestas_rota = []
        for i in range(len(rota) - 1):
            arestas_rota.append((rota[i], rota[i+1]))
        # Fechar o ciclo
        if len(rota) > 1:
            arestas_rota.append((rota[-1], rota[0]))
            
        nx.draw_networkx_edges(grafo, pos, edgelist=arestas_rota, edge_color='r', width=2)
        
        plt.title("Rota Otimizada (Híbrido Quântico-Clássico)")
        
        if nome_arquivo:
            plt.savefig(nome_arquivo)
            plt.close()
        else:
            # Em ambiente headless, não mostramos, apenas salvamos se pedido
            pass
