class AjustadorPerformance:
    """
    Ajusta hiperparâmetros do otimizador clássico baseado no histórico de execuções.
    """
    
    def __init__(self):
        self.historico = []

    def registrar_execucao(self, iteracoes, custo_final, tempo_execucao):
        """
        Registra métricas de uma execução.
        """
        self.historico.append({
            'iteracoes': iteracoes,
            'custo': custo_final,
            'tempo': tempo_execucao
        })

    def sugerir_hiperparametros(self):
        """
        Sugere novos hiperparâmetros (ex: maxiter do COBYLA) baseado na convergência média.
        """
        if not self.historico:
            return {'maxiter': 100} # Padrão
            
        # Exemplo simples: se a convergência é rápida, reduzimos iterações para economizar tempo
        # Se o custo final varia muito, aumentamos.
        
        media_custo = np.mean([h['custo'] for h in self.historico])
        
        # Lógica dummy para demonstração
        return {'maxiter': 150}
