class ArmazenadorRepository:
    """
    Camada de Armazenamento de Dados.
    Isola a colecao fisica de instancias da logica operacional do servico.
    """
    def __init__(self):
        self._armazenadores = []

    def adicionar(self, armazenador):
        self._armazenadores.append(armazenador)

    def listar_todos(self):
        return self._armazenadores