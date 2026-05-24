from abc import ABC, abstractmethod

# Definimos Funcionario como a superclasse da nossa hierarquia, usando ABC.
# A grande vantagem de usar ABC aqui é poder criar contratos firmes e seguros para o ecossistema da empresa.
class Funcionario(ABC):
    def __init__(self, nome: str, cpf: str):
        self.nome = nome
        self.cpf = cpf

    def mostrar_dados(self):
        print(f"Funcionário: {self.nome} | CPF: {self.cpf}")

    # Este método abstrato obriga qualquer nova subclasse a implementar sua própria lógica,
    # garantindo que o sistema nunca tente calcular a folha de pagamento de forma errada.
    @abstractmethod
    def calcular_pagamento(self) -> float:
        pass

# Aqui temos a nossa primeira subclasse: FuncionarioAssalariado.
class FuncionarioAssalariado(Funcionario):
    def __init__(self, nome: str, cpf: str, salario_mensal: float):
        super().__init__(nome, cpf)
        self.salario_mensal = salario_mensal

    # A sobrescrita de método ocorre aqui, onde moldamos o comportamento original para retornar o salário fixo.
    def calcular_pagamento(self) -> float:
        return self.salario_mensal

# Segunda subclasse criada na nossa árvore de especializações: FuncionarioHorista.
class FuncionarioHorista(Funcionario):
    def __init__(self, nome: str, cpf: str, horas_trabalhadas: float, valor_hora: float):
        super().__init__(nome, cpf)
        self.horas_trabalhadas = horas_trabalhadas
        self.valor_hora = valor_hora

    # Nova sobrescrita adaptando o cálculo para multiplicar as horas pelo valor recebido.
    def calcular_pagamento(self) -> float:
        return self.horas_trabalhadas * self.valor_hora

# E a terceira subclasse finalizando a hierarquia pedida: FuncionarioComissionado.
class FuncionarioComissionado(Funcionario):
    def __init__(self, nome: str, cpf: str, total_vendas: float, percentual_comissao: float):
        super().__init__(nome, cpf)
        self.total_vendas = total_vendas
        self.percentual_comissao = percentual_comissao

    # Mais uma sobrescrita alterando a lógica matemática com base em comissões por venda.
    def calcular_pagamento(self) -> float:
        return self.total_vendas * self.percentual_comissao

class Empresa:
    def __init__(self, nome: str):
        self.nome = nome
        self.lista_funcionarios = []

    def adicionar_funcionario(self, funcionario: Funcionario):
        self.lista_funcionarios.append(funcionario)

    def listar_funcionarios(self):
        print(f"\n--- Quadro de Funcionários: {self.nome} ---")
        for f in self.lista_funcionarios:
            f.mostrar_dados()

    def mostrar_folha_pagamento(self):
        print(f"\n--- Folha de Pagamento - {self.nome} ---")
        total_folha = 0.0
        # O polimorfismo se manifesta exatamente nesta linha: chamamos 'f.calcular_pagamento()' de forma
        # uniforme para todos, e cada tipo de funcionário resolve seu cálculo de um jeito diferente.
        for f in self.lista_funcionarios:
            salario = f.calcular_pagamento()
            total_folha += salario
            print(f"Nome: {f.nome} | Tipo: {type(f).__name__} | Salário: R${salario:.2f}")
        print(f"Valor Total da Folha: R${total_folha:.2f}")

if __name__ == "__main__":
    empresa = Empresa("InovaTech LTDA")
    
    assalariado = FuncionarioAssalariado("Carlos Roberto", "111.222.333-44", 4500.00)
    horista = FuncionarioHorista("Ana Beatriz", "555.666.777-88", 140, 30.0)
    comissionado = FuncionarioComissionado("Marcos Vinícius", "999.888.777-66", 50000.00, 0.06)
    
    empresa.adicionar_funcionario(assalariado)
    empresa.adicionar_funcionario(horista)
    empresa.adicionar_funcionario(comissionado)
    
    empresa.listar_funcionarios()
    empresa.mostrar_folha_pagamento()