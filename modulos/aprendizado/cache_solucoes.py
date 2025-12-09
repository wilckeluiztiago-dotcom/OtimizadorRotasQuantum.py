import hashlib
import json
import networkx as nx

class CacheSolucoes:
    """
    Armazena soluções de problemas já resolvidos para evitar recomputação.
    Útil para subgrafos que se repetem.
    """
    
    def __init__(self):
        self.cache = {}

    def _gerar_hash_grafo(self, grafo):
        """
        Gera um hash único para a estrutura do grafo e seus pesos.
        """
        # Normalizar o grafo para garantir que isomorfismos gerem o mesmo hash é complexo (GI problem).
        # Aqui usamos uma abordagem simplificada baseada na matriz de adjacência ordenada.
        # Para produção real, usaríamos algoritmos de canonização de grafos (ex: nauty/bliss)
        # ou apenas confiaríamos na estrutura fixa dos nós se eles forem estáticos.
        
        # Abordagem simples: string da matriz de adjacência arredondada
        adj = nx.to_numpy_array(grafo, weight='weight')
        adj_rounded = np.round(adj, 4) # Arredondar para evitar flutuação numérica
        return hashlib.md5(adj_rounded.tobytes()).hexdigest()

    def buscar_solucao(self, grafo):
        """
        Busca uma solução no cache.
        """
        chave = self._gerar_hash_grafo(grafo)
        return self.cache.get(chave)

    def salvar_solucao(self, grafo, solucao):
        """
        Salva uma solução no cache.
        """
        chave = self._gerar_hash_grafo(grafo)
        self.cache[chave] = solucao
