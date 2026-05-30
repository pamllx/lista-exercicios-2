class ArmazenadorNuvem:
    """
    Classe Independente (Parte B).
    Nao herda da superclasse nominal ArmazenadorBase, rompendo o acoplamento de heranca.
    Sua compatibilidade com o sistema e definida puramente por sua estrutura de metodos.
    """
    def __init__(self, provedor: str):
        self.provedor = provedor

    def salvar(self, dado: str) -> str:
        return f"[Nuvem API - {self.provedor}] Transmitindo payload via HTTPS: '{dado}'"