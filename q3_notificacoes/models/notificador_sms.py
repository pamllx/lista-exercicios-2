from models.notificador import Notificador

class NotificadorSMS(Notificador):
    def __init__(self, numero_celular: str):
        self.numero_celular = numero_celular

    def notificar(self, mensagem: str):
        return f"[SMS enviado para {self.numero_celular}] Mensagem: {mensagem}"