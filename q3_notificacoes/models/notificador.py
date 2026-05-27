from abc import ABC, abstractmethod

# O uso do ABC (Abstract Base Class) aqui cria um contrato formal para o sistema.
# Isso se encaixa perfeitamente neste dominio porque Email, SMS e App compartilham 
# a mesma essencia: todos sao meios de disparar mensagens, entao padronizamos o comportamento.
class Notificador(ABC):
    
    # Ao definir este metodo como abstrato, garantimos uma regra rigida de seguranca. 
    # Se alguma subclasse esquecer de implementar o notificar(), o interpretador do Python 
    # lancara um TypeError e impedira a criacao do objeto, evitando falhas no sistema.
    @abstractmethod
    def notificar(self, mensagem: str):
        pass