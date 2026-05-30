# Repare que nao ha heranca aqui. A classe funciona sem herdar explicitamente 
# do protocolo porque o Python avalia a compatibilidade pela presenca dos metodos.
class Boleto:
    def __init__(self, codigo: str, valor: float):
        self.codigo = codigo
        self.valor = valor

    def imprimir(self) -> str:
        return f"[BOLETO] Codigo: {self.codigo} | Valor: R$ {self.valor:.2f}"