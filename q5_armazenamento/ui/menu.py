def executar_menu(armazenamento_service):
    while True:
        print("\n=== SUBSISTEMA DE ARMAZENAMENTO COMPLEMENTAR ===")
        print("1. Processar Salvamento Geral (Polimorfismo)")
        print("0. Sair")
        opcao = input("Opcao: ").strip()

        if opcao == "1":
            dado = input("Insira os dados para o log de persistencia: ")
            print("\n--- Processando Operacoes de Escrita ---")
            resultados = armazenamento_service.processar_todos_os_armazenamentos(dado)
            
            if not resultados:
                print("Nenhum driver de armazenamento registrado.")
            else:
                for r in resultados:
                    print(r)

        elif opcao == "0":
            print("Encerrando conexoes de persistencia...")
            break
        else:
            print("Opcao invalida.")