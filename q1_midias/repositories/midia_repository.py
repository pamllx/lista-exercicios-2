class MidiaRepository:
    def __init__(self):
        self.midias = []

    def adicionar(self, midia):
        self.midias.append(midia)

    def listar_todas(self):
        return self.midias