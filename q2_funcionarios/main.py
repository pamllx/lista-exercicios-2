from repository.folha_pagamento import FolhaPagamento
from ui.menu import MenuRH

if __name__ == "__main__":
    # Inicializa o armazenamento dos dados dos funcionarios
    rh_dados = FolhaPagamento("Tecnologia e Engenharia")
    
    # Inicializa a interface de usuario passando os dados para ela
    interface_rh = MenuRH(rh_dados)
    
    # Inicia o loop do menu do sistema
    interface_rh.iniciar()