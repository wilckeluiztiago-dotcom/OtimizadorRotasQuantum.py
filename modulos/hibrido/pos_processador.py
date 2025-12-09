class PosProcessador:
    """
    Refina soluções quânticas (que podem ser aproximadas ou inválidas)
    usando algoritmos locais clássicos como 2-opt.
    """
    
    def __init__(self):
        pass

    def refinar_rota(self, grafo, rota_inicial):
        """
        Aplica a heurística 2-opt para melhorar uma rota existente.
        
        Args:
            grafo (nx.Graph): Grafo com as distâncias.
            rota_inicial (list): Lista de nós representando a rota.
            
        Returns:
            list: Rota otimizada.
        """
        melhor_rota = rota_inicial
        melhor_distancia = self._calcular_distancia_total(grafo, melhor_rota)
        melhorou = True
        
        while melhorou:
            melhorou = False
            for i in range(1, len(melhor_rota) - 2):
                for j in range(i + 1, len(melhor_rota)):
                    if j - i == 1: continue # Não troca arestas adjacentes
                    
                    nova_rota = melhor_rota[:]
                    # Inverte o segmento entre i e j
                    nova_rota[i:j] = better_route = melhor_rota[i:j][::-1] 
                    # Correção: a troca 2-opt inverte o segmento
                    nova_rota = melhor_rota[:i] + melhor_rota[i:j][::-1] + melhor_rota[j:]
                    
                    nova_distancia = self._calcular_distancia_total(grafo, nova_rota)
                    
                    if nova_distancia < melhor_distancia:
                        melhor_distancia = nova_distancia
                        melhor_rota = nova_rota
                        melhorou = True
                        
        return melhor_rota

    def _calcular_distancia_total(self, grafo, rota):
        distancia = 0
        for k in range(len(rota) - 1):
            u, v = rota[k], rota[k+1]
            if grafo.has_edge(u, v):
                distancia += grafo[u][v]['weight']
            else:
                distancia += 1000 # Penalidade grande
        return distancia
