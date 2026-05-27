def executar_menu(central_service):
    while True:
        print("\n=== CENTRAL DE NOTIFICACOES ===")
        print("1. Enviar mensagem geral")
        print("0. Sair")
        opcao = input("Escolha uma opcao: ").strip()

        if opcao == "1":
            mensagem = input("Digite o conteudo da mensagem a ser enviada: ")
            print("\n--- Disparando Notificacoes ---")
            resultados = central_service.enviar_para_todos(mensagem)
            
            if not resultados:
                print("Nenhum canal de notificacao registrado.")
            else:
                for r in resultados:
                    print(r)

        elif opcao == "0":
            print("Encerrando a central de notificacoes...")
            break
        else:
            print("Opcao invalida. Tente novamente.")