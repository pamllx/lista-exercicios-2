from models.midia import Midia

# A hierarquia de classes aparece perfeitamente definida aqui e nas demais subclasses, 
# onde Video estende a classe base e herda seus atributos.
class Video(Midia):
    def __init__(self, titulo: str, duracao: int, resolucao: str):
        super().__init__(titulo, duracao)
        self.resolucao = resolucao

    def reproduzir(self):
        return f"[Video] Reproduzindo '{self.titulo}' em qualidade {self.resolucao}"