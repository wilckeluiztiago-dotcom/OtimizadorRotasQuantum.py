import cirq
import numpy as np
from scipy.optimize import minimize
from .fabrica_circuitos import FabricaCircuitos
from config.configuracao import Configuracao

class OtimizadorHibrido:
    """
    Controla o loop de otimização híbrida (Clássico-Quântico).
    """
    
    def __init__(self):
        self.config = Configuracao()
        self.fabrica = FabricaCircuitos()
        self.simulador = cirq.Simulator()

    def otimizar(self, grafo):
        """
        Executa o algoritmo VQE/QAOA para encontrar a melhor configuração.
        
        Args:
            grafo (nx.Graph): Grafo do problema.
            
        Returns:
            dict: Resultado da otimização contendo parâmetros ótimos e bitstring.
        """
        p = self.config.PROFUNDIDADE_QAOA
        # Inicializar parâmetros aleatórios (gamma, beta)
        # 2 * p parâmetros no total
        params_iniciais = np.random.uniform(0, np.pi, 2 * p)
        
        def funcao_objetivo(params):
            gammas = params[:p]
            betas = params[p:]
            
            circuito = self.fabrica.criar_circuito_qaoa(grafo, gammas, betas)
            
            # Simular o circuito
            resultado = self.simulador.run(circuito, repetitions=100)
            
            # Calcular valor esperado do custo (simplificado)
            # Aqui deveríamos calcular <H_C>, mas vamos usar a média das amostras
            # para simplificar a demonstração sem calcular a matriz densidade completa
            contagens = resultado.histogram(key='resultado')
            
            custo_medio = 0
            total_amostras = 0
            
            for bitstring_int, contagem in contagens.items():
                # Converter int para lista de bits
                bits = [int(x) for x in format(bitstring_int, f'0{len(grafo.nodes)}b')]
                
                # Calcular custo do corte (MaxCut) ou rota para essa bitstring
                custo_amostra = self._calcular_custo_corte(grafo, bits)
                
                # Queremos minimizar o custo (ou maximizar o corte, então invertemos se for MaxCut)
                # Para TSP, queremos minimizar distância.
                # O QAOA padrão maximiza a função objetivo definida pelo Hamiltoniano de custo.
                # Se o Hamiltoniano codifica a distância, queremos minimizar <H>.
                # Se usarmos minimize do scipy, retornamos o valor direto.
                custo_medio += custo_amostra * contagem
                total_amostras += contagem
                
            return custo_medio / total_amostras

        # Otimização Clássica (COBYLA é bom para poucas chamadas e sem gradiente)
        resultado_opt = minimize(funcao_objetivo, params_iniciais, method='COBYLA', 
                                 options={'maxiter': self.config.ITERACOES_OTIMIZADOR})
        
        # Rodar circuito final com parâmetros ótimos
        gammas_opt = resultado_opt.x[:p]
        betas_opt = resultado_opt.x[p:]
        circuito_final = self.fabrica.criar_circuito_qaoa(grafo, gammas_opt, betas_opt)
        resultado_final = self.simulador.run(circuito_final, repetitions=1000)
        
        # Pegar a bitstring mais frequente
        contagens = resultado_final.histogram(key='resultado')
        melhor_bitstring_int = max(contagens, key=contagens.get)
        melhor_bitstring = [int(x) for x in format(melhor_bitstring_int, f'0{len(grafo.nodes)}b')]
        
        return {
            'parametros_otimos': resultado_opt.x,
            'custo_minimo': resultado_opt.fun,
            'melhor_solucao': melhor_bitstring
        }

    def _calcular_custo_corte(self, grafo, bits):
        """
        Calcula o custo associado a uma bitstring (ex: valor do corte MaxCut).
        Para TSP isso seria mais complexo, aqui usamos uma aproximação de custo de partição
        apenas para demonstrar o fluxo do QAOA.
        """
        custo = 0
        nodes = list(grafo.nodes)
        for u, v in grafo.edges:
            # Se os bits forem diferentes, a aresta foi cortada (para MaxCut)
            # Para TSP, a interpretação é diferente, mas mantemos a estrutura.
            # Vamos assumir que queremos MINIMIZAR a soma dos pesos das arestas entre grupos diferentes (exemplo)
            if bits[u] != bits[v]:
                custo += grafo[u][v]['weight']
        return custo
