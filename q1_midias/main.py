from repositories.midia_repository import MidiaRepository
from services.plataforma_service import PlataformaService
from ui.menu import executar_menu

from models.video import Video
from models.podcast import Podcast
from models.texto_narrado import TextoNarrado

if __name__ == "__main__":
    # Inicializacao das camadas
    repo = MidiaRepository()
    service = PlataformaService(repo)
    
    # Criacao obrigatoria pedida no enunciado de testes iniciais
    vid = Video("Aula de Engenharia de Software", 45, "1080p")
    pod = Podcast("DevTalks UFAM", 60, "Prof. Alternei")
    txt = TextoNarrado("Capitulo 3 - Encapsulamento", 15, "PT-BR")
    
    # Adicionando a plataforma
    service.adicionar_midia(vid)
    service.adicionar_midia(pod)
    service.adicionar_midia(txt)
    
    # Inicializando o sistema na camada de UI
    executar_menu(service)