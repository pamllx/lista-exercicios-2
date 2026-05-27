from abc import ABC, abstractmethod

# Resposta Teorica: Qual e a superclasse da hierarquia? 
# A superclasse da hierarquia e a classe Funcionario.
#
# Resposta Teorica: Qual a vantagem de usar ABC nesse caso?
# A vantagem e obrigar que todos os tipos de funcionarios (subclasses) 
# implementem a sua propria regra de pagamento (calcular_pagamento), 
# alem de impedir que um 'Funcionario' generico (que nao existe na vida real) 
# seja instanciado diretamente.
class Funcionario(ABC):
    def __init__(self, nome: str, cpf: str):
        self.nome = nome
        self.cpf = cpf

    def mostrar_dados(self):
        print(f"Nome: {self.nome} | CPF: {self.cpf}")

    @abstractmethod
    def calcular_pagamento(self) -> float:
        pass