def menu_hospedagens():
    while True:
        print("\n================================")
        print("  GERENCIAMENTO DE HOSPEDAGENS")
        print("================================")

        print("\n1 - Registrar hospedagem")
        print("2 - Consultar hospedagens ativas")
        print("3 - Finalizar hospedagem")
        print("4 - Consultar histórico de hospedagens")

        print("0 - Voltar ao menu principal")

        opcao = input("\nSelecione uma opção: ").strip()

        if opcao == "0":
            print("Retornando ao menu principal.")
            return
        elif opcao == "1":
            print("Opção selecionada: Registrar hospedagem")
        elif opcao == "2":
            print("Opção selecionada: Consultar hospedagens ativas")
        elif opcao == "3":
            print("Opção selecionada: Finalizar hospedagem")
        elif opcao == "4":
            print("Opção selecionada: Consultar histórico de hospedagens")
        else:
            print("Opção inválida.")