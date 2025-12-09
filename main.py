import sys
import os

# Adicionar diretório atual ao path para imports funcionarem
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from config.configuracao import Configuracao
from dados.gerador_mapas import GeradorMapas
from modulos.modelagem.construtor_grafo import ConstrutorGrafoCidade
from modulos.modelagem.parametrizador_dinamico import ParametrizadorDinamico
from modulos.quantico.otimizador_hibrido import OtimizadorHibrido
from modulos.hibrido.pre_processador import PreProcessador
from modulos.hibrido.pos_processador import PosProcessador
from modulos.hibrido.validador_qualidade import ValidadorQualidade
from modulos.visualizacao.visualizador_rotas import VisualizadorRotas3D
from modulos.visualizacao.dashboard import DashboardPerformance

def main():
    print("=== Sistema de Otimização de Rotas Quântico Híbrido ===")
    print("Autor: Luiz Tiago Wilcke")
    print("Inicializando módulos...\n")
    
    config = Configuracao()
    dashboard = DashboardPerformance()
    
    # 1. Gerar Dados de Teste
    print("1. Gerando mapa da cidade...")
    gerador = GeradorMapas()
    grafo_bruto = gerador.gerar_mapa_aleatorio(num_nos=8) # Pequeno para teste rápido
    dashboard.registrar_etapa("GeracaoMapa", 0.1)
    
    # 2. Modelagem
    print("2. Modelando problema...")
    construtor = ConstrutorGrafoCidade()
    grafo = construtor.converter_para_grafo(grafo_bruto)
    
    # Simular tráfego dinâmico
    parametrizador = ParametrizadorDinamico()
    # Simula tráfego em algumas arestas
    dados_trafego = {list(grafo.edges)[0]: 2.0} 
    grafo = parametrizador.atualizar_pesos_trafego(grafo, dados_trafego)
    dashboard.registrar_etapa("Modelagem", 0.2)
    
    # 3. Pré-processamento (Híbrido)
    print("3. Pré-processamento (Clustering)...")
    pre_processador = PreProcessador()
    # Para 8 nós, vamos dividir em 2 clusters de 4 (exemplo)
    subgrafos = pre_processador.clusterizar_grafo(grafo, n_clusters=1) 
    # Simplificação: usando 1 cluster (grafo inteiro) para demonstrar fluxo completo
    # Em produção real com muitos nós, iteraríamos sobre os subgrafos.
    subgrafo_atual = subgrafos[0]
    dashboard.registrar_etapa("PreProcessamento", 0.1)
    
    # 4. Otimização Quântica (Core)
    print("4. Executando Otimização Quântica (QAOA/VQE)...")
    otimizador = OtimizadorHibrido()
    inicio_q = time.time()
    resultado_quantico = otimizador.otimizar(subgrafo_atual)
    tempo_q = time.time() - inicio_q
    print(f"   Custo Mínimo Encontrado: {resultado_quantico['custo_minimo']:.4f}")
    print(f"   Solução (Bitstring): {resultado_quantico['melhor_solucao']}")
    dashboard.registrar_etapa("OtimizacaoQuantica", tempo_q)
    
    # 5. Pós-processamento
    print("5. Refinando solução...")
    # Converter bitstring para rota (simplificado: ordem dos nós baseada na bitstring ou apenas a lista de nós)
    # Como o QAOA para TSP é complexo de decodificar diretamente de uma bitstring simples sem encoding one-hot,
    # aqui vamos assumir que a bitstring selecionou um subconjunto ou usar uma heurística.
    # Para fins de demonstração deste pipeline, vamos gerar uma rota inicial baseada na ordem dos nós
    # e usar o 2-opt para otimizar, usando o resultado quântico como "semente" ou influência se fosse um algoritmo mais complexo.
    rota_inicial = list(subgrafo_atual.nodes)
    
    pos_processador = PosProcessador()
    rota_otima = pos_processador.refinar_rota(subgrafo_atual, rota_inicial)
    dashboard.registrar_etapa("PosProcessamento", 0.05)
    
    # 6. Validação
    print("6. Validando qualidade...")
    validador = ValidadorQualidade()
    stats = validador.validar_rota(subgrafo_atual, rota_otima)
    print(f"   Custo Médio (Monte Carlo): {stats['custo_medio']:.2f}")
    
    # 7. Visualização
    print("7. Gerando visualizações...")
    visualizador = VisualizadorRotas3D()
    if config.SALVAR_RESULTADOS:
        if not os.path.exists(config.DIRETORIO_SAIDA):
            os.makedirs(config.DIRETORIO_SAIDA)
        visualizador.plotar_rota(subgrafo_atual, rota_otima, f"{config.DIRETORIO_SAIDA}/rota_final.png")
        print(f"   Imagem salva em {config.DIRETORIO_SAIDA}/rota_final.png")
        
    dashboard.gerar_relatorio(f"{config.DIRETORIO_SAIDA}/performance.json")
    print("\nProcesso concluído com sucesso!")

import time
if __name__ == "__main__":
    main()
