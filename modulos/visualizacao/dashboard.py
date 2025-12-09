import json
import time

class DashboardPerformance:
    """
    Métricas em tempo real de qualidade e tempo.
    """
    
    def __init__(self):
        self.metricas = {
            'inicio': time.time(),
            'etapas': []
        }

    def registrar_etapa(self, nome, duracao, detalhes=None):
        self.metricas['etapas'].append({
            'nome': nome,
            'duracao': duracao,
            'detalhes': detalhes or {}
        })

    def gerar_relatorio(self, arquivo_saida="relatorio_performance.json"):
        self.metricas['tempo_total'] = time.time() - self.metricas['inicio']
        
        with open(arquivo_saida, 'w') as f:
            json.dump(self.metricas, f, indent=4)
            
        return self.metricas
