from models.midia import Midia

# Subclasse compondo a hierarquia
class TextoNarrado(Midia):
    def __init__(self, titulo: str, duracao: int, idioma: str):
        super().__init__(titulo, duracao)
        self.idioma = idioma

    def reproduzir(self):
        return f"[Texto Narrado] Lendo '{self.titulo}' no idioma: {self.idioma}"