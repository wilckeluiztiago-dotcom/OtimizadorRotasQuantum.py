from sklearn.neural_network import MLPRegressor
import numpy as np
import pickle
import os

class PreditorParametros:
    """
    Usa ML para prever os melhores parâmetros iniciais (gamma, beta) para o QAOA
    com base nas características do grafo, acelerando a convergência.
    """
    
    def __init__(self):
        # Modelo simples: MLP Regressor
        # Entrada: Características do grafo (densidade, peso médio, etc.)
        # Saída: Parâmetros (gamma, beta)
        self.modelo = MLPRegressor(hidden_layer_sizes=(10, 10), max_iter=500)
        self.treinado = False
        self.caminho_modelo = "dados/modelo_parametros.pkl"

    def extrair_features(self, grafo):
        """
        Extrai características numéricas do grafo para usar como input do modelo.
        """
        num_nos = grafo.number_of_nodes()
        num_arestas = grafo.number_of_edges()
        densidade = nx.density(grafo)
        
        pesos = [d['weight'] for u, v, d in grafo.edges(data=True)]
        peso_medio = np.mean(pesos) if pesos else 0
        peso_std = np.std(pesos) if pesos else 0
        
        return np.array([num_nos, num_arestas, densidade, peso_medio, peso_std])

    def prever_parametros(self, grafo):
        """
        Prevê parâmetros iniciais para o QAOA.
        """
        if not self.treinado:
            return None
            
        features = self.extrair_features(grafo).reshape(1, -1)
        return self.modelo.predict(features)[0]

    def treinar_online(self, grafo, parametros_otimos):
        """
        Atualiza o modelo com uma nova observação (Aprendizado Online simplificado).
        """
        features = self.extrair_features(grafo).reshape(1, -1)
        target = np.array(parametros_otimos).reshape(1, -1)
        
        # partial_fit permite treinamento incremental
        self.modelo.partial_fit(features, target)
        self.treinado = True
        
    def salvar_modelo(self):
        with open(self.caminho_modelo, 'wb') as f:
            pickle.dump(self.modelo, f)

    def carregar_modelo(self):
        if os.path.exists(self.caminho_modelo):
            with open(self.caminho_modelo, 'rb') as f:
                self.modelo = pickle.load(f)
                self.treinado = True
