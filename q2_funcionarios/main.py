from repositories.funcionario_repository import FuncionarioRepository
from services.empresa_service import EmpresaService
from ui.menu import executar_menu

from models.funcionario_assalariado import FuncionarioAssalariado
from models.funcionario_horista import FuncionarioHorista
from models.funcionario_comissionado import FuncionarioComissionado

def main():
    # 1. Configurando a camada de persistencia de dados
    repo = FuncionarioRepository()
    
    # 2. Configurando a camada de regras da Empresa
    service = EmpresaService(repo, "Tech Solutions Corp")
    
    # 3. Criando pelo menos um funcionario de cada tipo (conforme PDF)
    f_assalariado = FuncionarioAssalariado("Ana Silva", "111.111.111-11", 4500.00)
    f_horista = FuncionarioHorista("Carlos Souza", "222.222.222-22", 160, 25.00)
    f_comissionado = FuncionarioComissionado("Joao Mendes", "333.333.333-33", 50000.00, 5.0)
    
    # 4. Adicionando os funcionarios a empresa
    service.adicionar_funcionario(f_assalariado)
    service.adicionar_funcionario(f_horista)
    service.adicionar_funcionario(f_comissionado)
    
    # 5. Entregando o controle para o usuario no terminal
    executar_menu(service)

if __name__ == "__main__":
    main()