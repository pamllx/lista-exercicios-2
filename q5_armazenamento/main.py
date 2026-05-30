from repositories.armazenador_repository import ArmazenadorRepository
from services.armazenamento_service import ArmazenamentoService
from ui.menu import executar_menu

from models.armazenador_arquivo import ArmazenadorArquivo
from models.armazenador_banco import ArmazenadorBanco
from models.armazenador_nuvem import ArmazenadorNuvem

def main():
    repo = ArmazenadorRepository()
    servico = ArmazenamentoService(repo)
    
    # Instanciando os objetos descritos no roteiro de testes do PDF
    arq = ArmazenadorArquivo("relatorio_mensal.json")
    banco = ArmazenadorBanco("PostgreSQL_Cluster")
    nuvem = ArmazenadorNuvem("Google Cloud Storage")
    
    # Registrando no repositorio para o fluxo geral
    servico.registrar_armazenador(arq)
    servico.registrar_armazenador(banco)
    servico.registrar_armazenador(nuvem)
    
    # Execucao dos testes especificos da Parte C para provar as diferencas teoricas
    print("=== TESTES DE VALIDACAO DE INTERFACES (PARTE C) ===")
    
    # 1. Testando os armazenadores formais na funcao estrita
    print(servico.executar_salvamento_formal(arq, "Dados de Vendas"))
    
    # 2. Testando a classe independente na funcao formal (Deve ser rejeitada por nao herdar da classe base)
    print(servico.executar_salvamento_formal(nuvem, "Dados de Vendas"))
    
    # 3. Testando todos os tipos na funcao flexivel do protocolo (Todos devem passar com sucesso)
    print(servico.executar_salvamento_flexivel(banco, "Backup Infraestrutura"))
    print(servico.executar_salvamento_flexivel(nuvem, "Backup Infraestrutura"))
    print("===================================================\n")
    
    # Disparando a UI interativa
    executar_menu(servico)

if __name__ == "__main__":
    main()