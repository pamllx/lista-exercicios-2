from models.notificador import Notificador

class NotificadorEmail(Notificador):
    def __init__(self, endereco_email: str):
        self.endereco_email = endereco_email

    def notificar(self, mensagem: str):
        return f"[Email enviado para {self.endereco_email}] Mensagem: {mensagem}"