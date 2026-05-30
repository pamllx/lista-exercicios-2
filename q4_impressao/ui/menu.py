def executar_menu(impressao_service):
    while True:
        print("\n=== HUB CENTRAL DE IMPRESSAO (PROTOCOL) ===")
        print("1. Processar Fila de Impressao")
        print("0. Sair")
        opcao = input("Escolha uma opcao: ").strip()

        if opcao == "1":
            print("\n--- Enviando Documentos para a Impressora ---")
            resultados = impressao_service.processar_fila_impressao()
            
            if not resultados:
                print("Nenhum documento na fila de impressao.")
            else:
                for r in resultados:
                    print(r)

        elif opcao == "0":
            print("Encerrando o sistema de impressao...")
            break
        else:
            print("Opcao invalida. Tente novamente.")