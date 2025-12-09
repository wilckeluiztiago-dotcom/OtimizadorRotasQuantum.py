class GatewayAPI:
    """
    Interface simulada para receber pedidos de entrega e retornar rotas.
    Em produção, isso seria um app Flask/FastAPI.
    """
    
    def __init__(self, orquestrador):
        self.orquestrador = orquestrador

    def receber_pedido(self, dados_pedido):
        """
        Recebe um pedido de otimização.
        
        Args:
            dados_pedido (dict): Dados do pedido (locais, restrições).
            
        Returns:
            dict: Resposta com ID do job ou resultado síncrono.
        """
        print(f"Recebendo pedido de {dados_pedido.get('cliente', 'anonimo')}")
        
        # Simula processamento
        resultado = self.orquestrador.processar_pedido(dados_pedido)
        
        return {
            'status': 'sucesso',
            'rota': resultado['rota'],
            'custo': resultado['custo']
        }
