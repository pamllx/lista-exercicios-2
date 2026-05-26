from models.funcionario import Funcionario

class FolhaPagamento:
    def __init__(self, departamento: str):
        self.departamento = departamento
        self.funcionarios = []

    def cadastrar_funcionario(self, funcionario: Funcionario):
        self.funcionarios.append(funcionario)

    def listar_funcionarios(self):
        print(f"\n--- Colaboradores do Departamento: {self.departamento} ---")
        if not self.funcionarios:
            print("Nenhum funcionario registrado no sistema.")
            return
        for f in self.funcionarios:
            print("-" * 40)
            f.mostrar_dados()

    def processar_folha_total(self):
        print(f"\n--- Relatorio Financeiro de Pagamentos ---")
        if not self.funcionarios:
            print("Folha de pagamento zerada.")
            return
        
        total_acumulado = 0.0
        for f in self.funcionarios:
            salario_final = f.calcular_salario()
            print(f"Funcionario: {f.nome} | Recebe total de: R$ {salario_final:.2f}")
            total_acumulado += salario_final
            
        print("-" * 40)
        print(f"Custo Total da Folha Mensal: R$ {total_acumulado:.2f}")