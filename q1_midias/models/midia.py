from abc import ABC, abstractmethod

# Midia e a classe abstrata do sistema. 
# Ela nao deve ser instanciada diretamente porque atua apenas como um molde generico
# ou contrato estrutural. No mundo real, nao reproduzimos uma "midia" generica, 
# mas sim um conteudo de formato especifico (um video, um podcast, etc).
class Midia(ABC):
    def __init__(self, titulo: str, duracao: int):
        self.titulo = titulo
        self.duracao = duracao

    def mostrar_info(self):
        print(f"Titulo: {self.titulo} | Duracao: {self.duracao} min")

    @abstractmethod
    def reproduzir(self):
        pass