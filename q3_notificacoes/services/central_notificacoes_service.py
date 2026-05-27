class CentralNotificacoesService:
    def __init__(self, repository):
        self.repository = repository

    def adicionar_notificador(self, notificador):
        self.repository.adicionar(notificador)

    def enviar_para_todos(self, mensagem: str):
        notificadores = self.repository.listar_todos()
        resultados = []
        
        # Aqui o polimorfismo entra em acao na pratica.
        # Iteramos sobre uma lista de objetos com tipos diferentes (Email, SMS, App) 
        # e disparamos o mesmo metodo notificar() para todos eles. 
        # Nao precisamos usar 'if/else' para checar o tipo do objeto, pois cada um 
        # sabe automaticamente como executar sua propria versao da acao.
        for notificador in notificadores:
            resultados.append(notificador.notificar(mensagem))
            
        return resultados