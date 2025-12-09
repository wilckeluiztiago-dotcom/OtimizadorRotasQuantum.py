# Configurações Globais do Sistema de Otimização de Rotas Quântico

class Configuracao:
    """
    Classe central para armazenar configurações do sistema.
    """
    
    # Configurações do Grafo
    NUMERO_NOS_PADRAO = 5
    RAIO_CONEXAO = 1.5  # Distância máxima para conectar nós
    
    # Configurações Quânticas
    NUMERO_QUBITS = 5  # Deve corresponder ao número de nós para TSP simples
    PROFUNDIDADE_QAOA = 2  # Camadas p do QAOA
    ITERACOES_OTIMIZADOR = 100
    
    # Configurações de Simulação
    SEMENTE_ALEATORIA = 42
    
    # Configurações de Visualização
    MOSTRAR_GRAFICOS = False
    SALVAR_RESULTADOS = True
    DIRETORIO_SAIDA = "resultados"

    def __init__(self):
        pass
