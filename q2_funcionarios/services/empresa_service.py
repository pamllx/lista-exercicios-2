class EmpresaService:
    def __init__(self, repository, nome_empresa: str):
        self.repository = repository
        self.nome = nome_empresa

    def adicionar_funcionario(self, funcionario):
        self.repository.adicionar(funcionario)

    def listar_funcionarios(self):
        return self.repository.listar_todos()

    def mostrar_folha_pagamento(self):
        funcionarios = self.repository.listar_todos()
        
        # Resposta Teorica: Onde ocorre polimorfismo?
        # O polimorfismo ocorre neste laco for. Estamos iterando sobre uma lista 
        # que contem objetos diferentes (Assalariado, Horista, Comissionado) e 
        # mandando a mesma mensagem "calcular_pagamento()". O sistema polimorficamente
        # executa o calculo certo baseado na instancia em tempo de execucao.
        resultados = []
        for func in funcionarios:
            pagamento = func.calcular_pagamento()
            resultados.append((func.nome, pagamento))
        return resultados