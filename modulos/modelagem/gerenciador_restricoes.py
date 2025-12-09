class GerenciadorRestricoes:
    """
    Gerencia restrições do problema de entrega (horários, capacidades, etc.)
    e calcula penalidades para a função de custo.
    """
    
    def __init__(self):
        self.penalidade_base = 100.0

    def aplicar_penalidades(self, grafo, rota):
        """
        Calcula o custo total da rota incluindo penalidades por violação de restrições.
        
        Args:
            grafo (nx.Graph): O grafo da cidade.
            rota (list): Lista de nós visitados na ordem.
            
        Returns:
            float: Custo total ajustado.
        """
        custo_distancia = 0
        penalidade_total = 0
        
        # Calcular custo de distância
        for i in range(len(rota) - 1):
            u, v = rota[i], rota[i+1]
            if grafo.has_edge(u, v):
                custo_distancia += grafo[u][v]['weight']
            else:
                # Penalidade alta se tentar atravessar aresta inexistente
                penalidade_total += self.penalidade_base * 10
        
        # Adicionar volta ao início (TSP)
        if len(rota) > 1:
            u, v = rota[-1], rota[0]
            if grafo.has_edge(u, v):
                custo_distancia += grafo[u][v]['weight']
            else:
                penalidade_total += self.penalidade_base * 10

        # Verificações de restrições (exemplo: capacidade, janelas de tempo)
        # Aqui seria implementada a lógica específica de negócio
        
        return custo_distancia + penalidade_total

    def verificar_validade_rota(self, grafo, rota):
        """
        Verifica se uma rota é válida (visita todos os nós uma vez).
        """
        nos_esperados = set(grafo.nodes())
        nos_visitados = set(rota)
        
        if len(rota) != len(nos_esperados):
            return False
            
        if nos_visitados != nos_esperados:
            return False
            
        return True
