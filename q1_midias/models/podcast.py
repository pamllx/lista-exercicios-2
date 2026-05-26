from models.midia import Midia

# Subclasse que herda de Midia (Hierarquia)
class Podcast(Midia):
    def __init__(self, titulo: str, duracao: int, apresentador: str):
        super().__init__(titulo, duracao)
        self.apresentador = apresentador

    # Sobrescrita do método abstrato da classe mãe
    def reproduzir(self):
        print(f"[Podcast] Iniciando '{self.titulo}' com o host {self.apresentador}...")