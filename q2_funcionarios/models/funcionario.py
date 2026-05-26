from abc import ABC, abstractmethod

class Funcionario(ABC):
    def __init__(self, nome: str, matricula: str, salario_base: float):
        self.nome = nome
        self.matricula = matricula
        self._salario_base = salario_base  # Atributo Protegido

    def mostrar_dados(self):
        print(f"Matricula: {self.matricula} | Nome: {self.nome} | Salario Base: R$ {self._salario_base:.2f}")

    @abstractmethod
    def calcular_salario(self) -> float:
        pass