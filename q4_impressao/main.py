from typing import Protocol

# O contrato deste exercício está estabelecido de forma estrutural bem aqui pelo Protocolo Imprimivel.
class Imprimivel(Protocol):
    def imprimir(self) -> None:
        ...

# As classes abaixo funcionam perfeitamente sem herdar explicitamente de ninguém porque o 'Protocol'
# adota a filosofia de Duck Typing (Tipagem Estrutural). O Python checa as assinaturas dos métodos, e não o parentesco.
class Boleto:
    def __init__(self, codigo: str, valor: float):
        self.codigo = codigo
        self.valor = valor

    def imprimir(self):
        print(f"[Impressão] Boleto Bancário | Código: {self.codigo} | Valor: R${self.valor:.2f}")

class Etiqueta:
    def __init__(self, destinatario: str, endereco: str):
        self.destinatario = destinatario
        self.endereco = endereco

    def imprimir(self):
        print(f"[Impressão] Etiqueta de Envio | Para: {self.destinatario} | Endereço: {self.endereco}")

class RelatorioSimples:
    def __init__(self, titulo: str):
        self.titulo = titulo

    def imprimir(self):
        print(f"[Impressão] Relatório Gerencial | Título: {self.titulo}")

# A principal diferença em relação ao sistema de mídias (Questão 1) é o desacoplamento:
# Esta função processa os itens sem exigir que eles pertençam a uma árvore genealógica rígida de herança.
def processar_impressao(item: Imprimivel):
    item.imprimir()

if __name__ == "__main__":
    b = Boleto("83491024823", 249.90)
    e = Etiqueta("Juliana Mendes", "Rua das Flores, nº 50")
    r = RelatorioSimples("Resumo Técnico de TI de Maio")
    
    print("\n--- Testando Impressão via Protocolos Estruturais ---")
    processar_impressao(b)
    processar_impressao(e)
    processar_impressao(r)