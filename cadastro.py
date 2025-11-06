funcionarios = []

while True:
    print("\n1 - Adicionar funcionário")
    print("2 - Listar funcionários")
    print("3 - Buscar por nome")
    print("4 - Média salarial")
    print("5 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        nome = input("Nome: ")
        salario = float(input("Salário: "))
        funcionarios.append({"nome": nome, "salario": salario})
        print("Funcionário adicionado!")

    elif opcao == "2":
        for f in funcionarios:
            print(f"Nome: {f['nome']}, Salário: R${f['salario']:.2f}")

    elif opcao == "3":
        nome_busca = input("Digite o nome: ")
        for f in funcionarios:
            if f["nome"].lower() == nome_busca.lower():
                print(f"Nome: {f['nome']}, Salário: R${f['salario']:.2f}")
                break
        else:
            print("Funcionário não encontrado.")

    elif opcao == "4":
        if funcionarios:
            media = sum(f["salario"] for f in funcionarios) / len(funcionarios)
            print(f"Média salarial: R${media:.2f}")
        else:
            print("Nenhum funcionário cadastrado.")

    elif opcao == "5":
        print("Saindo...")
        break

    else:
        print("Opção inválida!")
