import cirq
import numpy as np
from config.configuracao import Configuracao

class FabricaCircuitos:
    """
    Gera circuitos quânticos parametrizados (QAOA) para problemas de otimização.
    """
    
    def __init__(self):
        self.config = Configuracao()

    def criar_circuito_qaoa(self, grafo, gammas, betas):
        """
        Cria um circuito QAOA para o problema definido pelo grafo.
        
        Args:
            grafo (nx.Graph): Grafo do problema.
            gammas (list): Parâmetros gamma para o Hamiltoniano de custo.
            betas (list): Parâmetros beta para o Hamiltoniano misturador.
            
        Returns:
            cirq.Circuit: Circuito QAOA construído.
        """
        qubits = [cirq.GridQubit(0, i) for i in range(len(grafo.nodes))]
        circuito = cirq.Circuit()
        
        # Superposição inicial (Hadamard em todos os qubits)
        circuito.append(cirq.H.on_each(qubits))
        
        # Camadas do QAOA
        for i in range(self.config.PROFUNDIDADE_QAOA):
            # Hamiltoniano de Custo (baseado nas arestas do grafo)
            # Para MaxCut/TSP simplificado, usamos portas ZZ
            for u, v in grafo.edges:
                peso = grafo[u][v]['weight']
                # Rzz(theta) = exp(-i * theta * Z * Z)
                # O ângulo depende do peso e do parâmetro gamma
                angulo = gammas[i] * peso
                circuito.append(cirq.ZZ(qubits[u], qubits[v]) ** (angulo / np.pi))
                
            # Hamiltoniano Misturador (Rx em todos os qubits)
            # Rx(theta) = exp(-i * theta * X)
            for q in qubits:
                circuito.append(cirq.rx(2 * betas[i]).on(q))
                
        # Medição final
        circuito.append(cirq.measure(*qubits, key='resultado'))
        
        return circuito
