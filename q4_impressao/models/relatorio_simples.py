# Apenas implementando o metodo estipulado no protocolo estrutural.
class RelatorioSimples:
    def __init__(self, titulo: str):
        self.titulo = titulo

    def imprimir(self) -> str:
        return f"[RELATORIO] Titulo: {self.titulo} - Conteudo resumido gerado com sucesso."