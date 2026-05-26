from repository.folha_pagamento import FolhaPagamento
from models.gerente import Gerente
from models.desenvolvedor import Desenvolvedor

class MenuRH:
    def __init__(self, folha: FolhaPagamento):
        self.folha = folha

    def exibir_menu(self):
        print(f"\n===== SISTEMA DE RH - DEPT: {self.folha.departamento.upper()} =====")
        print("1. Cadastrar Gerente")
        print("2. Cadastrar Desenvolvedor")
        print("3. Listar Fichas dos Funcionarios")
        print("4. Calcular Total da Folha de Pagamento")
        print("0. Sair")
        print("====================================================")

    def iniciar(self):
        while True:
            self.exibir_menu()
            opcao = input("Escolha uma acao de RH: ").strip()

            if opcao == "1":
                nome = input("Nome do Gerente: ")
                matricula = input("Matricula/ID: ")
                salario = float(input("Salario Base (R$): "))
                bonus = float(input("Valor do Bonus de Gerencia (R$): "))
                
                gerente = Gerente(nome, matricula, salario, bonus)
                self.folha.cadastrar_funcionario(gerente)
                print("[Sucesso] Gerente inserido na base de dados!")

            elif opcao == "2":
                nome = input("Nome do Desenvolvedor: ")
                matricula = input("Matricula/ID: ")
                salario = float(input("Salario Base (R$): "))
                linguagem = input("Principal Linguagem de Programacao: ")
                
                dev = Desenvolvedor(nome, matricula, salario, linguagem)
                self.folha.cadastrar_funcionario(dev)
                print("[Sucesso] Desenvolvedor inserido na base de dados!")

            elif opcao == "3":
                self.folha.listar_funcionarios()

            elif opcao == "4":
                self.folha.processar_folha_total()

            elif opcao == "0":
                print("Fechando sistema corporativo de RH... Ate mais!")
                break
            else:
                print("[Erro] Comando invalido.")