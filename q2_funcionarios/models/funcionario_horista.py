from models.funcionario import Funcionario

class FuncionarioHorista(Funcionario):
    def __init__(self, nome: str, cpf: str, horas_trabalhadas: float, valor_hora: float):
        super().__init__(nome, cpf)
        self.horas_trabalhadas = horas_trabalhadas
        self.valor_hora = valor_hora

    # Sobrescrita do metodo para a regra do horista
    def calcular_pagamento(self) -> float:
        return self.horas_trabalhadas * self.valor_hora