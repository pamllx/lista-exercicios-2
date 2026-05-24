from abc import ABC, abstractmethod

# A classe Notificador atua como o nosso contrato formal usando a estrutura ABC.
# Faz todo sentido usar ABC aqui porque queremos blindar a central e padronizar como os avisos saem.
class Notificador(ABC):
    # Se alguma subclasse esquecer de implementar este método, o Python gera um erro clássico
    # de 'TypeError' logo na tentativa de criação do objeto, impedindo que o código defeituoso rode.
    @abstractmethod
    def notificar(self, mensagem: str):
        pass

class NotificadorEmail(Notificador):
    def notificar(self, mensagem: str):
        print(f"[E-mail] Enviando correio eletrônico: {mensagem}")

class NotificadorSMS(Notificador):
    def notificar(self, mensagem: str):
        print(f"[SMS] Disparando mensagem de texto: {mensagem}")

class NotificadorApp(Notificador):
    def notificar(self, mensagem: str):
        print(f"[App Push] Enviando alerta flutuante no app: {mensagem}")

class CentralNotificacoes:
    def __init__(self):
        self.lista_notificadores = []

    def adicionar_notificador(self, notificador: Notificador):
        self.lista_notificadores.append(notificador)

    def enviar_para_todos(self, mensagem: str):
        print(f"\n--- Disparando Notificações via Central ---")
        # O polimorfismo ganha vida nesta linha, onde um único loop dispara múltiplos canais
        # de comunicação acionando o método '.notificar()' correspondente de cada classe filha.
        for n in self.lista_notificadores:
            n.notificar(mensagem)

if __name__ == "__main__":
    central = CentralNotificacoes()
    
    central.adicionar_notificador(NotificadorEmail())
    central.adicionar_notificador(NotificadorSMS())
    central.adicionar_notificador(NotificadorApp())
    
    central.enviar_para_todos("Seu pedido foi faturado e enviado para a transportadora!")