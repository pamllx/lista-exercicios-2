from repositories.notificador_repository import NotificadorRepository
from services.central_notificacoes_service import CentralNotificacoesService
from ui.menu import executar_menu

from models.notificador_email import NotificadorEmail
from models.notificador_sms import NotificadorSMS
from models.notificador_app import NotificadorApp

def main():
    repo = NotificadorRepository()
    central = CentralNotificacoesService(repo)
    
    n_email = NotificadorEmail("contato@empresa.com.br")
    n_sms = NotificadorSMS("(11) 98888-7777")
    n_app = NotificadorApp("@joao_dev")
    
    central.adicionar_notificador(n_email)
    central.adicionar_notificador(n_sms)
    central.adicionar_notificador(n_app)
    
    executar_menu(central)

if __name__ == "__main__":
    main()