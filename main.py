def main():
    while True:
        print("\n================================")
        print("      NODAL HOTEL MANAGEMENT")
        print("================================")

        print("\n1 - Hóspedes")
        print("2 - Quartos")
        print("3 - Hospedagens")
        
        print("0 - Encerrar sistema")

        opcao = input("\nSelecione uma opção: ").strip()

        if opcao == "0":
            print("Sistema encerrado.")
            break
        elif opcao == "1": 
            print("Opção selecionada: Hóspedes")
        elif opcao == "2":
            print("Opção selecionada: Quartos")
        elif opcao == "3":
            print("Opção selecionada: Hospedagens")
        else:
            print("Opção inválida.")

main()