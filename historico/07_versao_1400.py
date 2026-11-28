
# PROJETO RAUL - ACADEMIA RAUL FITNESS

def exibir_menu():
    print("\n================================")
    print("       ACADEMIA FINIZOLA FITNESS")
    print("================================")
    print("1 - Cadastrar aluno")
    print("2 - Consultar alunos")
    print("3 - Cadastrar plano")
    print("4 - Consultar planos")
    print("5 - Sair")
    print("================================")


# CADASTRO DE ALUNOS
def cadastrar_aluno(alunos):
    print("\n--- CADASTRO DE ALUNO ---")

    nome = input("Digite o nome do aluno: ").strip()
    cpf = input("Digite o CPF do aluno: ").strip()

    if not nome or not cpf:
        print("Erro: Nome e CPF são obrigatórios!")
        return

    for aluno in alunos:
        if aluno["cpf"] == cpf:
            print("Erro: Este CPF já está cadastrado!")
            return

    alunos.append({
        "nome": nome,
        "cpf": cpf
    })

    print("\nAluno cadastrado com sucesso!")


# CONSULTA DE ALUNOS
def consultar_alunos(alunos):
    print("\n--- LISTA DE ALUNOS ---")

    if not alunos:
        print("Nenhum aluno cadastrado.")
    else:
        for aluno in alunos:
            print("Nome:", aluno["nome"])
            print("CPF:", aluno["cpf"])
            print("----------------------")

    input("\nPressione ENTER para voltar ao menu...")


# CADASTRO DE PLANOS
def cadastrar_plano(planos):
    print("\n--- CADASTRO DE PLANO ---")

    nome = input("Nome do plano: ").strip()

    if not nome:
        print("Erro: Informe o nome do plano!")
        return

    for plano in planos:
        if plano["nome"].lower() == nome.lower():
            print("Erro: Este plano já está cadastrado!")
            return

    try:
        duracao = int(input("Duração em meses: "))
        valor = float(
            input("Valor original do plano (R$): ").replace(",", ".")
        )
        desconto = float(
            input("Desconto em porcentagem (%): ").replace(",", ".")
        )
        limite = int(input("Limite de aulas por semana: "))

        if duracao <= 0 or valor <= 0 or limite <= 0:
            print("Erro: Os valores devem ser maiores que zero!")
            return

        if desconto < 0 or desconto > 100:
            print("Erro: O desconto deve estar entre 0 e 100%!")
            return

    except ValueError:
        print("Erro: Digite valores numéricos válidos!")
        return

    valor_final = valor - (valor * desconto / 100)

    plano = {
        "nome": nome,
        "duracao": duracao,
        "valor": valor,
        "desconto": desconto,
        "valor_final": valor_final,
        "limite": limite
    }

    planos.append(plano)

    print("\nPlano cadastrado com sucesso!")
    print(f"Valor original: R$ {valor:.2f}")
    print(f"Desconto: {desconto:.0f}%")
    print(f"Valor final: R$ {valor_final:.2f}")


# CONSULTA DE PLANOS
def consultar_planos(planos):
    print("\n--- PLANOS DA ACADEMIA ---")

    if not planos:
        print("Nenhum plano cadastrado.")
    else:
        for plano in planos:
            print("\nPlano:", plano["nome"])
            print("Duração:", plano["duracao"], "meses")
            print(f"Valor original: R$ {plano['valor']:.2f}")
            print("Desconto:", plano["desconto"], "%")
            print(f"Valor final: R$ {plano['valor_final']:.2f}")
            print("Aulas por semana:", plano["limite"])
            print("--------------------------")

    input("\nPressione ENTER para voltar ao menu...")


# PROGRAMA PRINCIPAL
def main():
    alunos = []
    planos = []

    while True:
        exibir_menu()

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            cadastrar_aluno(alunos)

        elif opcao == "2":
            consultar_alunos(alunos)

        elif opcao == "3":
            cadastrar_plano(planos)

        elif opcao == "4":
            consultar_planos(planos)

        elif opcao == "5":
            print("Encerrando o sistema...")
            break

        else:
            print("Opção inválida! Tente novamente.")


if __name__ == "__main__":
    main()
