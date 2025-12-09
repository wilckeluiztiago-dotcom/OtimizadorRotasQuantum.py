class GerenciadorMultiTenancy:
    """
    Gerencia contextos isolados para múltiplas empresas logísticas.
    """
    
    def __init__(self):
        self.clientes = {}

    def registrar_cliente(self, id_cliente, config_especifica=None):
        """
        Registra um novo cliente no sistema.
        """
        self.clientes[id_cliente] = {
            'config': config_especifica or {},
            'historico_pedidos': []
        }

    def obter_contexto(self, id_cliente):
        """
        Retorna o contexto (configurações) do cliente.
        """
        return self.clientes.get(id_cliente)
