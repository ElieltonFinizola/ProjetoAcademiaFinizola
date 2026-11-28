

# PROJETO RAUL - ACADEMIA RAUL FITNESS

def exibir_menu():
    print("\n================================")
    print("       ACADEMIA FINIZOLA FITNESS")
    print("================================")
    print("1 - Cadastrar aluno")
    print("2 - Consultar alunos")
    print("3 - Sair")
    print("================================")


def cadastrar_aluno(alunos):
    print("\n--- CADASTRO DE ALUNO ---")

    nome = input("Digite o nome do aluno: ")
    cpf = input("Digite o CPF do aluno: ")

    if not nome.strip() or not cpf.strip():
        print("Erro: Nome e CPF são obrigatórios!")
        return

    for aluno in alunos:
        if aluno["cpf"] == cpf:
            print("Erro: Este CPF já está cadastrado!")
            return

    aluno = {
        "nome": nome,
        "cpf": cpf
    }

    alunos.append(aluno)

    print("\nAluno cadastrado com sucesso!")



def consultar_alunos(alunos):
    print("\n--- LISTA DE ALUNOS ---")

    if len(alunos) == 0:
        print("Nenhum aluno cadastrado.")
    else:
        for aluno in alunos:
            print(f"Nome: {aluno['nome']}")
            print(f"CPF: {aluno['cpf']}")
            print("----------------------")

    input("\nPressione ENTER para voltar ao menu...")



def main():
    alunos = []

    while True:
        exibir_menu()

       opcao = input("Escolha uma opção: ").strip()

    print(f"\nVocê digitou a opção: {opcao}")

        print("Você escolheu a opção:", opcao)

        if opcao == "1":
            cadastrar_aluno(alunos)

        elif opcao == "2":
            consultar_alunos(alunos)

        elif opcao == "3":
            print("Encerrando o sistema...")
            break

        else:
            print("Opção inválida! Tente novamente.")


if __name__ == "__main__":
    main()

