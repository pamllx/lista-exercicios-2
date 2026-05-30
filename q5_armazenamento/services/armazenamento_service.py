from protocols.salvavel_protocol import SalvavelProtocol
from models.armazenador_base import ArmazenadorBase

class ArmazenamentoService:
    """
    Camada de Regras de Negocio.
    Centraliza os fluxos de execucao, demonstrando de forma clara as duas
    abordagens de checagem de tipos (nominal vs estrutural).
    """
    def __init__(self, repository):
        self.repository = repository

    def registrar_armazenador(self, armazenador):
        self.repository.adicionar(armazenador)

    def executar_salvamento_formal(self, armazenador: ArmazenadorBase, dado: str) -> str:
        """
        Funcao Formal (Parte C).
        Utiliza checagem estrita de tipo nominal. Rejeita qualquer objeto
        que nao faca parte da arvore de heranca do ArmazenadorBase.
        """
        if not isinstance(armazenador, ArmazenadorBase):
            return "Falha de Tipagem Nominal: O objeto nao herda de ArmazenadorBase!"
        return armazenador.salvar(dado)

    def executar_salvamento_flexivel(self, objeto: SalvavelProtocol, dado: str) -> str:
        """
        Funcao Flexivel (Parte C).
        Utiliza checagem baseada em estrutura (Duck Typing). Aceita qualquer objeto
        desde que ele implemente as assinaturas exigidas no protocolo.
        """
        if not isinstance(objeto, SalvavelProtocol):
            return "Falha de Tipagem Estrutural: O objeto nao cumpre o protocolo Salvavel!"
        return objeto.salvar(dado)

    def processar_todos_os_armazenamentos(self, dado: str):
        componentes = self.repository.listar_todos()
        resultados = []
        for comp in componentes:
            # Polimorfismo dinamico aplicado de maneira uniforme
            resultados.append(comp.salvar(dado))
        return resultados