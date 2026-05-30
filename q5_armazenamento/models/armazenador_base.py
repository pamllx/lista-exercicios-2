from abc import ABC, abstractmethod

class ArmazenadorBase(ABC):
    """
    Contrato Nominal via ABC (Parte A).
    Estabelece uma superclasse abstrata rigida. Define a identidade comum 
    e obriga todas as subclasses da hierarquia a implementar o metodo abstrato.
    """
    def __init__(self, identificador: str):
        self.identificador = identificador

    @abstractmethod
    def salvar(self, dado: str) -> str:
        pass