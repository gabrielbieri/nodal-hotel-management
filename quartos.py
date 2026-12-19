def menu_quartos():
    while True:
        print("\n================================")
        print("    GERENCIAMENTO DE QUARTOS")
        print("================================")

        print("\n1 - Cadastrar quarto")
        print("2 - Listar quartos")
        print("3 - Consultar quartos disponíveis")
        print("4 - Atualizar quarto")

        print("0 - Voltar ao menu principal")

        opcao = input("\nSelecione uma opção: ").strip()

        if opcao == "0":
            print("Retornando ao menu principal.")
            return
        elif opcao == "1":
            print("Opção selecionada: Cadastrar quarto")
        elif opcao == "2":
            print("Opção selecionada: Listar quartos")
        elif opcao == "3":
            print("Opção selecionada: Consultar quartos disponíveis")
        elif opcao == "4":
            print("Opção selecionada: Atualizar quarto")
        else:
            print("Opção inválida.")