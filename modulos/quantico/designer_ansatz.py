import cirq

class DesignerAnsatz:
    """
    Cria ansatzes customizados (Hardware Efficient, etc.) para problemas logísticos
    quando o QAOA padrão não é suficiente ou muito custoso.
    """
    
    def __init__(self):
        pass

    def criar_ansatz_hardware_efficient(self, num_qubits, profundidade, parametros):
        """
        Cria um ansatz eficiente para hardware (camadas de rotações e emaranhamento).
        
        Args:
            num_qubits (int): Número de qubits.
            profundidade (int): Número de camadas.
            parametros (list): Lista plana de parâmetros rotacionais.
            
        Returns:
            cirq.Circuit: Circuito variacional.
        """
        qubits = [cirq.GridQubit(0, i) for i in range(num_qubits)]
        circuito = cirq.Circuit()
        
        idx_param = 0
        
        for d in range(profundidade):
            # Camada de rotações Ry e Rz
            for q in qubits:
                if idx_param < len(parametros):
                    circuito.append(cirq.ry(parametros[idx_param]).on(q))
                    idx_param += 1
                if idx_param < len(parametros):
                    circuito.append(cirq.rz(parametros[idx_param]).on(q))
                    idx_param += 1
                    
            # Camada de emaranhamento (CNOTs em anel)
            for i in range(num_qubits - 1):
                circuito.append(cirq.CNOT(qubits[i], qubits[i+1]))
            if num_qubits > 1:
                circuito.append(cirq.CNOT(qubits[-1], qubits[0]))
                
        return circuito
