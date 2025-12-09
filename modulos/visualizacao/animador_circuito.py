import cirq

class AnimadorCircuitoQuantico:
    """
    Gera representações visuais do circuito quântico.
    """
    
    def __init__(self):
        pass

    def desenhar_circuito(self, circuito):
        """
        Retorna a representação em texto do circuito (pode ser salvo em arquivo).
        """
        return str(circuito)

    def salvar_diagrama(self, circuito, arquivo_saida):
        """
        Salva o diagrama do circuito em um arquivo de texto.
        """
        diagrama = self.desenhar_circuito(circuito)
        with open(arquivo_saida, 'w') as f:
            f.write(diagrama)
