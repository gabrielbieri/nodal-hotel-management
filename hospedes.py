def menu_hospedes():
    while True:
        print("\n================================")
        print("    GERENCIAMENTO DE HÓSPEDES")
        print("================================")

        print("\n1 - Cadastrar hóspede")
        print("2 - Listar hóspedes")
        print("3 - Buscar hóspede")
        print("4 - Atualizar hóspede")

        print("0 - Voltar ao menu principal")

        opcao = input("\nSelecione uma opção: ").strip()

        if opcao == "0":
            print("Retornando ao menu principal.")
            return
        elif opcao == "1":
            print("Opção selecionada: Cadastrar hóspedes")
        elif opcao == "2":
            print("Opção selecionada: Listar hóspedes")
        elif opcao == "3":
            print("Opção selecionada: Buscar hóspede")
        elif opcao == "4":
            print("Opção selecionada: Atualizar hóspede")
        else:
            print("Opção inválida.")