from models.midia import Midia

# Camada de dados responsável pelo gerenciamento e armazenamento da lista de mídias
class Plataforma:
    def __init__(self, nome: str):
        self.nome = nome
        self.lista_midias = []

    def adicionar_midia(self, midia: Midia):
        self.lista_midias.append(midia)

    def listar_midias(self):
        print(f"\n--- Mídias Cadastradas na Plataforma {self.nome} ---")
        if not self.lista_midias:
            print("Nenhuma mídia cadastrada ainda.")
            return
        for midia in self.lista_midias:
            midia.mostrar_info()

    def reproduzir_todas(self):
        print(f"\n--- Reproduzindo Conteúdos Polimorficamente ---")
        if not self.lista_midias:
            print("Nenhum conteúdo disponível para reproduzir.")
            return
        # Aqui o polimorfismo acontece de forma limpa
        for midia in self.lista_midias:
            midia.reproduzir()