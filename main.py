import hospedes
import quartos
import hospedagens

def main():

    lista_hospedes = []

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
            hospedes.menu_hospedes(lista_hospedes)
        elif opcao == "2":
            print("Opção selecionada: Quartos")
            quartos.menu_quartos()
        elif opcao == "3":
            print("Opção selecionada: Hospedagens")
            hospedagens.menu_hospedagens()
        else:
            print("Opção inválida.")

if __name__ == "__main__":
    main()