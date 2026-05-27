class FuncionarioRepository:
    def __init__(self):
        self.funcionarios = []

    def adicionar(self, funcionario):
        self.funcionarios.append(funcionario)

    def listar_todos(self):
        return self.funcionarios