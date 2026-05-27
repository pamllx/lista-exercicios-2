def executar_menu(plataforma_service):
    while True:
        print(f"\n=== {plataforma_service.nome} ===")
        print("1. Listar Todas as Midias")
        print("2. Reproduzir Todas as Midias")
        print("0. Sair")
        opcao = input("Escolha uma opcao: ").strip()

        if opcao == "1":
            midias = plataforma_service.listar_midias()
            print("\n--- Midias Cadastradas ---")
            for m in midias:
                m.mostrar_info()

        elif opcao == "2":
            print("\n--- Reproducao em Massa ---")
            resultados = plataforma_service.reproduzir_todas()
            for r in resultados:
                print(r)

        elif opcao == "0":
            print("Encerrando Plataforma...")
            break
        else:
            print("Opcao invalida.")