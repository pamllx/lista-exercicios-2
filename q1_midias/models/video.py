from models.midia import Midia

# Subclasse que herda de Midia (Hierarquia)
class Video(Midia):
    def __init__(self, titulo: str, duracao: int, resolucao: str):
        super().__init__(titulo, duracao)
        self.resolucao = resolucao

    # Sobrescrita do método abstrato da classe mãe
    def reproduzir(self):
        print(f"[Vídeo] Reproduzindo '{self.titulo}' em {self.resolucao}...")