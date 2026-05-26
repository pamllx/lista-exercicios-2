from models.funcionario import Funcionario

class Gerente(Funcionario):
    def __init__(self, nome: str, matricula: str, salario_base: float, bonus_gerencial: float):
        super().__init__(nome, matricula, salario_base)
        self.__bonus_gerencial = bonus_gerencial  # Atributo Privado

    def calcular_salario(self) -> float:
        return self._salario_base + self.__bonus_gerencial

    def mostrar_dados(self):
        super().mostrar_dados()
        print(f"Cargo: Gerente | Bonus Adicional: R$ {self.__bonus_gerencial:.2f}")