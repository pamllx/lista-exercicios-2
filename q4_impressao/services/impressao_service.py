from protocols.imprimivel_protocol import ImprimivelProtocol
from repositories.documento_repository import DocumentoRepository

class ImpressaoService:
    """
    Camada de Regras de Negocio (Service).
    Coordena as operacoes do sistema de impressao, aplicando as regras
    sobre as abstracoes sem depender de implementacoes rigidas.
    """
    def __init__(self, repository: DocumentoRepository):
        self.repository = repository

    def registrar_item(self, item):
        self.repository.adicionar(item)

    def processar_impressao(self, item: ImprimivelProtocol) -> str:
        """
        Demonstracao pratica de Tipagem Estrutural (Duck Typing).
        Este metodo nao exige heranca nominal. Qualquer objeto que implemente 
        a estrutura definida no ImprimivelProtocol sera aceito de forma polimorfica,
        garantindo um design de software altamente desacoplado.
        """
        if not isinstance(item, ImprimivelProtocol):
            return "Erro: O objeto fornecido nao e compativel com o protocolo Imprimivel!"
        return item.imprimir()

    def processar_fila_impressao(self):
        itens = self.repository.listar_todos()
        resultados = []
        for item in itens:
            # O polimorfismo ocorre de forma dinamica aqui, delegando a execucao
            # para o metodo 'imprimir' de cada classe especifica em tempo de execucao.
            resultados.append(self.processar_impressao(item))
        return resultados