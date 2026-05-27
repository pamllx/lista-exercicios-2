class PlataformaService:
    def __init__(self, repository):
        self.repository = repository
        self.nome = "Plataforma Educacional UFAM"

    def adicionar_midia(self, midia):
        self.repository.adicionar(midia)

    def listar_midias(self):
        return self.repository.listar_todas()

    def reproduzir_todas(self):
        midias = self.repository.listar_todas()
        execucoes = []
        
        # O polimorfismo ocorre de forma nitida neste bloco de laco. 
        # O sistema interage com uma lista de objetos de formatos diferentes 
        # (Video, Podcast e TextoNarrado) e invoca o mesmo metodo "reproduzir()". 
        # Gracas ao polimorfismo, cada objeto executa sua propria implementacao da acao.
        for midia in midias:
            execucoes.append(midia.reproduzir())
        return execucoes