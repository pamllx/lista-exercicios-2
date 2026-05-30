from models.armazenador_base import ArmazenadorBase

class ArmazenadorBanco(ArmazenadorBase):
    """
    Subclasse Formal (Parte A).
    Especializacao do ArmazenadorBase para persistencia relacional ou estruturada.
    """
    def salvar(self, dado: str) -> str:
        return f"[Banco de Dados - {self.identificador}] Executando comando INSERT: '{dado}'"