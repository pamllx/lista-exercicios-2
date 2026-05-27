from models.midia import Midia

# Subclasse compondo a hierarquia
class Podcast(Midia):
    def __init__(self, titulo: str, duracao: int, apresentador: str):
        super().__init__(titulo, duracao)
        self.apresentador = apresentador

    def reproduzir(self):
        return f"[Podcast] Tocando episodio com {self.apresentador}: '{self.titulo}'"