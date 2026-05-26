from models.funcionario import Funcionario

class Desenvolvedor(Funcionario):
    def __init__(self, nome: str, matricula: str, salario_base: float, linguagem: str):
        super().__init__(nome, matricula, salario_base)
        self.linguagem = linguagem

    def calcular_salario(self) -> float:
        return self._salario_base * 1.10

    def mostrar_dados(self):
        super().mostrar_dados()
        print(f"Cargo: Desenvolvedor | Linguagem Foco: {self.linguagem}")