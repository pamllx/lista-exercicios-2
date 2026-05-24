from abc import ABC, abstractmethod
from typing import Protocol, runtime_checkable

# --- PARTE A: O contrato baseado em herança formal (Nominal) é estabelecido por esta ABC. ---
# Essa abordagem estrita com ABC faz mais sentido quando você domina a arquitetura e quer blindar as classes filhas.
class Armazenador(ABC):
    @abstractmethod
    def salvar(self, dado: str):
        pass

class ArmazenadorArquivo(Armazenador):
    def salvar(self, dado: str):
        print(f"[ABC] Salvando o dado '{dado}' em Arquivo Local.")

class ArmazenadorBanco(Armazenador):
    def salvar(self, dado: str):
        print(f"[ABC] Inserindo o dado '{dado}' em Banco de Dados SQL.")


# --- PARTE B: O contrato estrutural e flexível é desenhado a partir deste Protocolo. ---
# Essa linha com Protocol faz muito sentido quando lidamos com plugins ou integrações onde as classes não são parentes.
@runtime_checkable
class Salvavel(Protocol):
    def salvar(self, dado: str) -> None:
        ...

class ArmazenadorNuvem:
    def salvar(self, dado: str):
        print(f"[Protocol] Efetuando upload de '{dado}' para Nuvem S3.")


# --- PARTE C: Analisando o nível de rigidez de cada função ---

# Esta função usa a abordagem mais rígida, rejeitando qualquer objeto que não herde diretamente de Armazenador.
def executar_salvamento_formal(armazenador: Armazenador, dado: str):
    armazenador.salvar(dado)

# Já esta função usa a abordagem mais flexível, aceitando qualquer classe contanto que ela possua a estrutura certa.
def executar_salvamento_flexivel(objeto: Salvavel, dado: str):
    objeto.salvar(dado)


if __name__ == "__main__":
    arq = ArmazenadorArquivo()
    banco = ArmazenadorBanco()
    nuvem = ArmazenadorNuvem()
    
    informacao = "Dados_Sensiveis_2026"
    
    print("\n--- Teste de Salvamento Formal (Baseado em ABC) ---")
    executar_salvamento_formal(arq, informacao)
    executar_salvamento_formal(banco, informacao)
    
    print("\n--- Teste de Salvamento Flexível (Baseado em Protocol) ---")
    executar_salvamento_flexivel(arq, informacao)
    executar_salvamento_flexivel(banco, informacao)
    executar_salvamento_flexivel(nuvem, informacao)