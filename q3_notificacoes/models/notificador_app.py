from models.notificador import Notificador

class NotificadorApp(Notificador):
    def __init__(self, nome_usuario: str):
        self.nome_usuario = nome_usuario

    def notificar(self, mensagem: str):
        return f"[Notificacao Push no App para {self.nome_usuario}] Mensagem: {mensagem}"