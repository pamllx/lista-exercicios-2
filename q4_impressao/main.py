from repositories.documento_repository import DocumentoRepository
from services.impressao_service import ImpressaoService
from ui.menu import executar_menu

from models.boleto import Boleto
from models.etiqueta import Etiqueta
from models.relatorio_simples import RelatorioSimples

def main():
    repo = DocumentoRepository()
    servico = ImpressaoService(repo)
    
    # Instanciando os objetos solicitados no enunciado da Questao 4
    boleto_luz = Boleto("34191.79001", 150.45)
    etiqueta_envio = Etiqueta("Carlos Silva", "Av. Rodrigo Otavio, 6200")
    relatorio_anual = RelatorioSimples("Desempenho Comercial 2026")
    
    # Registrando na nossa arquitetura baseada na Aula 16
    servico.registrar_item(boleto_luz)
    servico.registrar_item(etiqueta_envio)
    servico.registrar_item(relatorio_anual)
    
    # Chamando o menu interativo
    executar_menu(servico)

if __name__ == "__main__":
    main()