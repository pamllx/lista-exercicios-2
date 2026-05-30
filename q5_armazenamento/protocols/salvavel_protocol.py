from typing import Protocol, runtime_checkable

@runtime_checkable
class SalvavelProtocol(Protocol):
    """
    Contrato Estrutural (Parte B).
    Define uma interface flexivel baseada em capacidade. Qualquer componente 
    que possua o metodo 'salvar' com esta assinatura sera considerado um 
    objeto compativel em tempo de execucao, sem necessidade de heranca.
    """
    def salvar(self, dado: str) -> str:
        ...