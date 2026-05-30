from typing import Protocol, runtime_checkable

# Onde esta o contrato nesse caso? O contrato esta exatamente aqui, definido 
# de forma estrutural por este Protocolo. Ao contrario de uma classe ABC, 
# as classes que seguem esse protocolo nao precisam herdar explicitamente dele.
# Esse modelo se aproxima do "Duck Typing" ("se anda como pato e grasna como pato, 
# entao e um pato"). A diferenca crucial para a Questao 1 e que la a tipagem e nominal 
# (exige vinculo formal de parentesco), enquanto aqui o Python valida apenas se o objeto 
# possui a estrutura/comportamento esperados, oferecendo muito menos acoplamento.
@runtime_checkable
class ImprimivelProtocol(Protocol):
    def imprimir(self) -> str:
        ...