from repository.plataforma import Plataforma
from models.video import Video
from models.podcast import Podcast
from models.texto_narrado import TextoNarrado

# Camada de Interface de Usuário responsável exclusiva por ler inputs e mostrar prints
class MenuPrincipal:
    def __init__(self, plataforma: Plataforma):
        self.plataforma = plataforma

    def exibir_opcoes(self):
        print(f"\n===== MENU {self.plataforma.nome.upper()} =====")
        print("1. Cadastrar Vídeo")
        print("2. Cadastrar Podcast")
        print("3. Cadastrar Texto Narrado")
        print("4. Listar Todas as Mídias")
        print("5. Reproduzir Todos os Conteúdos")
        print("0. Sair do Sistema")
        print("=============================")

    def iniciar(self):
        while True:
            self.exibir_opcoes()
            opcao = input("Escolha uma opção: ").strip()

            if opcao == "1":
                titulo = input("Título do Vídeo: ")
                duracao = int(input("Duração (min): "))
                resolucao = input("Resolução (ex: 1080p): ")
                video = Video(titulo, duracao, resolucao)
                self.plataforma.adicionar_midia(video)
                print("✅ Vídeo cadastrado com sucesso!")

            elif opcao == "2":
                titulo = input("Título do Podcast: ")
                duracao = int(input("Duração (min): "))
                host = input("Nome do Apresentador: ")
                podcast = Podcast(titulo, duracao, host)
                self.plataforma.adicionar_midia(podcast)
                print("✅ Podcast cadastrado com sucesso!")

            elif opcao == "3":
                titulo = input("Título do Texto Narrado: ")
                duracao = int(input("Duração (min): "))
                idioma = input("Idioma: ")
                texto = TextoNarrado(titulo, duracao, idioma)
                self.plataforma.adicionar_midia(texto)
                print("✅ Texto narrado cadastrado com sucesso!")

            elif opcao == "4":
                self.plataforma.listar_midias()

            elif opcao == "5":
                self.plataforma.reproduzir_todas()

            elif opcao == "0":
                print("Encerrando o sistema de mídias... Até logo! 👋")
                break
            else:
                print("❌ Opção inválida! Digite um número do menu.")