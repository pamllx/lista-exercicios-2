# Nao precisa de 'extends' ou heranca formal, mantendo o design desacoplado.
class Etiqueta:
    def __init__(self, destinatario: str, endereco: str):
        self.destinatario = destinatario
        self.endereco = endereco

    def imprimir(self) -> str:
        return f"[ETIQUETA] Destinatario: {self.destinatario} | Endereco: {self.endereco}"