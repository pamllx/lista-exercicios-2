from abc import ABC, abstractmethod

# Esta é a classe abstrata do sistema (o molde conceitual). 
# Ela não pode ser instanciada diretamente e define os atributos comuns a todas as mídias.
class Midia(ABC):
    def __init__(self, titulo: str, duracao: int):
        self.titulo = titulo
        self.duracao = duracao

    def mostrar_info(self):
        print(f"Título: {self.titulo} | Duração: {self.duracao} min")

    # Método abstrato: obriga as classes filhas a criarem suas próprias versões de execução
    @abstractmethod
    def reproduzir(self):
        pass