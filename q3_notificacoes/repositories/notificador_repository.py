class NotificadorRepository:
    def __init__(self):
        self.notificadores = []

    def adicionar(self, notificador):
        self.notificadores.append(notificador)

    def listar_todos(self):
        return self.notificadores