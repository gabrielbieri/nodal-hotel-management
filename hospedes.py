def menu_hospedes(lista_hospedes):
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
            cadastrar_hospede(lista_hospedes)
        elif opcao == "2":
            print("Opção selecionada: Listar hóspedes")
            listar_hospedes(lista_hospedes)
        elif opcao == "3":
            print("Opção selecionada: Buscar hóspede")
            buscar_hospede(lista_hospedes)
        elif opcao == "4":
            print("Opção selecionada: Atualizar hóspede")
            atualizar_hospede(lista_hospedes)
        else:
            print("Opção inválida.")


def cadastrar_hospede(lista_hospedes):
    while True:
        print("\n================================")
        print("      CADASTRO DE HÓSPEDES")
        print("================================")

        nome = solicitar_nome()
        documento = solicitar_documento(lista_hospedes)
        telefone = solicitar_telefone()

        id_hospede = len(lista_hospedes) + 1

        cadastro = {
            "id": id_hospede,
            "nome": nome,
            "documento": documento,
            "telefone": telefone,
        }

        while True:
            print("\n================================")
            print("       REVISÃO DO CADASTRO")
            print("================================")
            mostrar_cadastro(cadastro)
            print("\n1 - Confirmar cadastro")
            print("2 - Alterar informações")
            print("3 - Recomeçar cadastro")
            print("0 - Cancelar cadastro")

            opcao = input("\nSelecione uma opção: ").strip()

            if opcao == "1":
                lista_hospedes.append(cadastro)
                print("\nHóspede cadastrado com sucesso!")
                print(f"Identificador: {id_hospede}")
                return
            elif opcao == "2":
                alterar_campo_cadastro(cadastro, lista_hospedes)
            elif opcao == "3":
                break
            elif opcao == "0":
                print("\nCadastro cancelado.")
                return
            else:
                print("Opção inválida.")


def solicitar_id():
    while True:
        id_hospede = input("\nInforme o ID: ").strip()

        if not (id_hospede.isdigit() and id_hospede.isascii()):
            print("ID inválido.")
            continue

        id_hospede = int(id_hospede)

        if id_hospede <= 0:
            print("ID inválido.")
            continue

        return id_hospede


def solicitar_nome():
    while True:
        nome = input("\nNome completo: ").strip()

        if validar_nome(nome):
            return nome
        print(
            "Nome inválido. Use apenas letras, espaços,"
            " hífens ou apóstrofos (mínimo de 2 letras)."
        )


def solicitar_documento(lista_hospedes, id_hospede_atual=None):
    while True:
        documento = input("\nDocumento: ").strip().upper()

        if not validar_documento(documento):
            print("Documento inválido. Use o formato DOC-001.")
            continue

        hospede_existente = buscar_hospede_por_documento(
            lista_hospedes,
            documento,
        )

        if (
            hospede_existente is None
            or hospede_existente["id"] == id_hospede_atual
        ):
            return documento

        mostrar_cadastro(hospede_existente)
        print("\nJá existe um hóspede cadastrado com esse documento.")


def solicitar_telefone():
    while True:
        telefone = normalizar_telefone(input("\nTelefone: "))

        if validar_telefone(telefone):
            return telefone

        print(
            "Telefone inválido. Informe o DDD "
            "e o número (10 ou 11 dígitos)."
        )


def validar_nome(nome):
    nome = nome.strip()

    if len(nome) < 2:
        return False

    if not nome[0].isalpha() or not nome[-1].isalpha():
        return False

    for i in range(1, len(nome) - 1):
        if nome[i] in "-'":
            if not nome[i - 1].isalpha() or not nome[i + 1].isalpha():
                return False

    apenas_letras = nome.replace(" ", "").replace("-", "").replace("'", "")

    return len(apenas_letras) >= 2 and apenas_letras.isalpha()


def validar_documento(documento):
    documento = documento.strip().upper()

    if len(documento) != 7:
        return False

    if not documento.startswith("DOC-"):
        return False

    numeros = documento[4:]

    return numeros.isdigit() and numeros.isascii()


def normalizar_telefone(telefone):
    telefone = telefone.strip()

    for caractere in "()- ":
        telefone = telefone.replace(caractere, "")
    return telefone


def validar_telefone(telefone):
    return (
        len(telefone) in (10, 11)
        and telefone.isdigit()
        and telefone.isascii()
    )


def buscar_hospede_por_documento(lista_hospedes, documento):
    documento = documento.strip().upper()

    for hospede in lista_hospedes:
        if hospede["documento"] == documento:
            return hospede
    return None


def mostrar_cadastro(hospede):
    print(f"\nID: {hospede['id']}")
    print(f"Nome: {hospede['nome']}")
    print(f"Documento: {hospede['documento']}")
    print(f"Telefone: {hospede['telefone']}")


def alterar_campo_cadastro(cadastro, lista_hospedes):
    while True:
        print("\n1 - Alterar nome")
        print("2 - Alterar documento")
        print("3 - Alterar telefone")
        print("0 - Voltar à revisão")

        opcao = input("\nSelecione a opção: ").strip()

        if opcao == "1":
            cadastro["nome"] = solicitar_nome()
            return
        elif opcao == "2":
            cadastro["documento"] = solicitar_documento(lista_hospedes)
            return
        elif opcao == "3":
            cadastro["telefone"] = solicitar_telefone()
            return
        elif opcao == "0":
            return
        else:
            print("Opção inválida.")


def listar_hospedes(lista_hospedes):
    if not lista_hospedes:
        print("\nNão há registros encontrados.")
        return

    print("\n================================================================")
    print("                    HÓSPEDES CADASTRADOS")
    print("================================================================")
    print(f"\n{'ID':<5}{'Nome':<30}{'Documento':<14}{'Telefone':<15}")
    print("-" * 64)

    for cadastro in lista_hospedes:
        print(
            f"{cadastro['id']:<5}"
            f"{cadastro['nome']:<30.27s}"
            f"{cadastro['documento']:<14}"
            f"{cadastro['telefone']:<15}"
        )
    print("-" * 64)
    print(f"Total de hóspedes: {len(lista_hospedes)}")


def buscar_hospede(lista_hospedes):
    if not lista_hospedes:
        print("Não há registros encontrados")
        return

    while True:
        print("\n================================")
        print("       BUSCA DE HÓSPEDES")
        print("================================")
        print("\n1 - Buscar por identificador")
        print("2 - Buscar por documento")
        print("3 - Buscar por nome")
        print("4 - Buscar por telefone")
        print("0 - Voltar ao menu de hóspedes")

        opcao = input("\nSelecione uma opção: ").strip()

        if opcao == "0":
            print("\nBusca cancelada.")
            return
        elif opcao == "1":
            id_hospede = solicitar_id()
            hospede = buscar_hospede_por_id(lista_hospedes, id_hospede)

            if hospede is None:
                resultado = []
            else:
                resultado = [hospede]
        elif opcao == "2":
            while True:
                documento = input("Informe o documento: ").strip().upper()

                if not validar_documento(documento):
                    print("Documento inválido.")
                    continue

                hospede = buscar_hospede_por_documento(
                    lista_hospedes,
                    documento,
                )

                if hospede is None:
                    resultado = []
                else:
                    resultado = [hospede]
                break
        elif opcao == "3":
            while True:
                nome = input("Informe o nome: ").strip()

                if not nome:
                    print("Nome inválido.")
                    continue

                resultado = buscar_hospede_por_nome(lista_hospedes, nome)
                break
        elif opcao == "4":
            while True:
                telefone = normalizar_telefone(input("Informe o telefone: "))

                if not validar_telefone(telefone):
                    print("Telefone inválido.")
                    continue

                resultado = buscar_hospede_por_telefone(
                    lista_hospedes,
                    telefone,
                )
                break
        else:
            print("Opção inválida.")
            continue

        apresentar_resultados_busca(resultado)
        return


def buscar_hospede_por_id(lista_hospedes, id_hospede):
    for cadastro in lista_hospedes:
        if id_hospede == cadastro["id"]:
            return cadastro
    return None


def buscar_hospede_por_nome(lista_hospedes, nome):
    nome = nome.strip().lower()
    resultados = []

    if not nome:
        return resultados

    for cadastro in lista_hospedes:
        if nome in cadastro["nome"].lower():
            resultados.append(cadastro)

    return resultados


def buscar_hospede_por_telefone(lista_hospedes, telefone):
    telefone = normalizar_telefone(telefone)
    resultados = []

    if not validar_telefone(telefone):
        return resultados

    for cadastro in lista_hospedes:
        if telefone == cadastro["telefone"]:
            resultados.append(cadastro)

    return resultados


def apresentar_resultados_busca(resultados):
    if not resultados:
        print("Nenhum hóspede encontrado.")
    elif len(resultados) == 1:
        mostrar_cadastro(resultados[0])
    else:
        listar_hospedes(resultados)


def atualizar_hospede(lista_hospedes):
    if not lista_hospedes:
        print("Nenhum hóspede cadastrado.")
        return

    id_hospede = solicitar_id()
    hospede_original = buscar_hospede_por_id(lista_hospedes, id_hospede)

    if hospede_original is None:
        print("Nenhum hóspede encontrado com esse identificador.")
        return

    hospede_provisorio = hospede_original.copy()

    while True:
        print("\n================================")
        print("     ATUALIZAÇÃO DE HÓSPEDE")
        print("================================")
        mostrar_cadastro(hospede_provisorio)
        print("\n1 - Alterar nome")
        print("2 - Alterar documento")
        print("3 - Alterar telefone")
        print("4 - Confirmar alterações")
        print("0 - Cancelar atualização")

        opcao = input("\nSelecione uma opção: ").strip()

        if opcao == "0":
            print("\nAtualização cancelada.")
            return
        elif opcao == "1":
            hospede_provisorio["nome"] = solicitar_nome()
        elif opcao == "2":
            hospede_provisorio["documento"] = solicitar_documento(
                lista_hospedes,
                hospede_provisorio["id"],
            )
        elif opcao == "3":
            hospede_provisorio["telefone"] = solicitar_telefone()
        elif opcao == "4":
            if hospede_original == hospede_provisorio:
                print("Nenhuma alteração realizada.")
                return

            hospede_original.update(hospede_provisorio)
            print("Alteração realizada com sucesso.")
            return
        else:
            print("Opção inválida.")
