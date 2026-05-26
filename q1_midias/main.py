from repository.plataforma import Plataforma
from ui.menu import MenuPrincipal

# Ponto de partida do programa que inicializa a infraestrutura das camadas
if __name__ == "__main__":
    # Inicializa o repositório
    plataforma_dados = Plataforma("Ufam Play")
    
    # Inicializa a interface injetando o repositório nela
    interface_usuario = MenuPrincipal(plataforma_dados)
    
    # Dá partida no loop do menu interativo
    interface_usuario.iniciar()