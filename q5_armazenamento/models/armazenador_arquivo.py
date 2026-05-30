from models.armazenador_base import ArmazenadorBase

class ArmazenadorArquivo(ArmazenadorBase):
    """
    Subclasse Formal (Parte A).
    Especializacao do ArmazenadorBase focada na persistencia em sistemas de arquivos locais.
    """
    def salvar(self, dado: str) -> str:
        return f"[Arquivo Local - {self.identificador}] Escrevendo em disco: '{dado}'"