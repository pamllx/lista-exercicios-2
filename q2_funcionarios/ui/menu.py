def executar_menu(empresa_service):
    while True:
        print(f"\n=== {empresa_service.nome.upper()} - PAINEL DE RH ===")
        print("1. Listar Funcionarios")
        print("2. Gerar Folha de Pagamento")
        print("0. Sair")
        opcao = input("Escolha uma opcao: ").strip()

        if opcao == "1":
            funcionarios = empresa_service.listar_funcionarios()
            print("\n--- Lista de Funcionarios ---")
            if not funcionarios:
                print("Nenhum funcionario cadastrado.")
            for f in funcionarios:
                f.mostrar_dados()

        elif opcao == "2":
            print("\n--- Folha de Pagamento Consolidada ---")
            folha = empresa_service.mostrar_folha_pagamento()
            if not folha:
                print("Folha de pagamento vazia.")
            for nome, pagamento in folha:
                print(f"Funcionario: {nome} | Remuneracao: R$ {pagamento:.2f}")

        elif opcao == "0":
            print("Encerrando o sistema de RH...")
            break
        else:
            print("Opcao invalida.")