class DocumentoRepository:
    """
    Camada de Persistencia de Dados (Repository).
    Responsavel exclusivamente por gerenciar o armazenamento em memoria 
    dos objetos do sistema, isolando a colecao das regras de negocio.
    """
    def __init__(self):
        self.itens = []

    def adicionar(self, item):
        self.itens.append(item)

    def listar_todos(self):
        return self.itens