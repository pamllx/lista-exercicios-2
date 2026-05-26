from models.midia import Midia

# Subclasse que herda de Midia (Hierarquia)
class TextoNarrado(Midia):
    def __init__(self, titulo: str, duracao: int, idioma: str):
        super().__init__(titulo, duracao)
        self.idioma = idioma

    # Sobrescrita do método abstrato da classe mãe
    def reproduzir(self):
        print(f"[Texto Narrado] Lendo '{self.titulo}' no idioma: {self.idioma}...")