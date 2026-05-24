from abc import ABC, abstractmethod

# Criamos a classe Midia herdando de ABC para definir que esta é a classe abstrata do sistema,
# servindo apenas como um modelo conceitual que não deve ser instanciado diretamente.
class Midia(ABC):
    def __init__(self, titulo: str, duracao: int):
        self.titulo = titulo
        self.duracao = duracao

    def mostrar_info(self):
        print(f"Título: {self.titulo} | Duração: {self.duracao} min")

    @abstractmethod
    def reproduzir(self):
        pass

# A hierarquia do sistema começa a aparecer aqui, onde a subclasse Video
# estende e herda diretamente os atributos da classe base Midia.
class Video(Midia):
    def __init__(self, titulo: str, duracao: int, resolucao: str):
        super().__init__(titulo, duracao)
        self.resolucao = resolucao

    def reproduzir(self):
        print(f"[Vídeo] Reproduzindo '{self.titulo}' em {self.resolucao}...")

# Dando continuidade à hierarquia, criamos a classe Podcast também herdando de Midia.
class Podcast(Midia):
    def __init__(self, titulo: str, duracao: int, apresentador: str):
        super().__init__(titulo, duracao)
        self.apresentador = apresentador

    def reproduzir(self):
        print(f"[Podcast] Iniciando '{self.titulo}' com o host {self.apresentador}...")

# Aqui fechamos a estrutura de hierarquia com a subclasse TextoNarrado.
class TextoNarrado(Midia):
    def __init__(self, titulo: str, duracao: int, idioma: str):
        super().__init__(titulo, duracao)
        self.idioma = idioma

    def reproduzir(self):
        print(f"[Texto Narrado] Lendo '{self.titulo}' no idioma: {self.idioma}...")

class Plataforma:
    def __init__(self, nome: str):
        self.nome = nome
        self.lista_midias = []

    def adicionar_midia(self, midia: Midia):
        self.lista_midias.append(midia)

    def listar_midias(self):
        print(f"\n--- Mídias Cadastradas na Plataforma {self.nome} ---")
        for midia in self.lista_midias:
            midia.mostrar_info()

    def reproduzir_todas(self):
        print(f"\n--- Reproduzindo Conteúdos Polimorficamente ---")
        # É exatamente nesta linha que o polimorfismo acontece: o código faz uma chamada genérica
        # para '.reproduzir()' e cada objeto responde com o comportamento específico da sua subclasse.
        for midia in self.lista_midias:
            midia.reproduzir()

if __name__ == "__main__":
    plataforma = Plataforma("Ufam Play")
    
    # Note que criamos apenas objetos das subclasses (Video, Podcast, TextoNarrado).
    # Não faria sentido instanciar a classe 'Midia' diretamente porque ela é abstrata e genérica demais.
    vid = Video("Aula Avançada de OOP", 45, "1080p")
    pod = Podcast("PodDev Ep 05", 62, "Prof. Alternei")
    txt = TextoNarrado("Livro Engenharia de Software", 12, "Português")
    
    plataforma.adicionar_midia(vid)
    plataforma.adicionar_midia(pod)
    plataforma.adicionar_midia(txt)
    
    plataforma.listar_midias()
    plataforma.reproduzir_todas()