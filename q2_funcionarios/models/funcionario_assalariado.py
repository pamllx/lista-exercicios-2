from models.funcionario import Funcionario

# Resposta Teorica: Quais sao as subclasses?
# FuncionarioAssalariado, FuncionarioHorista e FuncionarioComissionado sao as subclasses.
class FuncionarioAssalariado(Funcionario):
    def __init__(self, nome: str, cpf: str, salario_mensal: float):
        super().__init__(nome, cpf)
        self.salario_mensal = salario_mensal

    # Resposta Teorica: Onde ocorre sobrescrita?
    # A sobrescrita ocorre aqui e nas demais subclasses, onde redefinimos 
    # o metodo abstrato calcular_pagamento() da superclasse com regras especificas.
    def calcular_pagamento(self) -> float:
        return self.salario_mensal