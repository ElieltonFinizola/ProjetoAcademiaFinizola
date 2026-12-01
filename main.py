
from validacoes import normalizar_cpf, validar_cpf, pode_trancar, verificar_permissao

from banco import (
    criar_banco,
    salvar_aluno,
    listar_alunos,
    salvar_plano,
    listar_planos,
    criar_tabela_matriculas,
    salvar_matricula,
    listar_matriculas,
    salvar_pagamento,
    salvar_trancamento,
    reativar_matriculas,
    salvar_frequencia, atualizar_pagamentos_vencidos,
    cadastrar_planos_oficiais
)




# PROJETO RAUL - ACADEMIA FINIZOLA FITNESS

def exibir_menu():
    print("\n================================")
    print("       ACADEMIA FINIZOLA FITNESS")
    print("================================")
    print("1 - Cadastrar aluno")
    print("2 - Consultar alunos")
    print("3 - Cadastrar plano")
    print("4 - Consultar planos")
    print("5 - Matricular aluno")
    print("6 - Consultar matrículas")
    print("7 - Registrar pagamento")
    print("8 - Trancar matrícula")
    print("9 - Registrar frequência")
    print("10 - Consultar frequência")
    print("11 - Sair")
    print("12 - Cadastrar usuário")
    print("13 - Minha matrícula")




# CADASTRO DE ALUNOS



def cadastrar_aluno(alunos):
    print("\n===== CADASTRO DE ALUNOS =====")

    nome = input("Digite o nome do aluno: ").strip()
    cpf = normalizar_cpf(input("Digite o CPF: "))

    if not nome:
        print("Erro: O nome é obrigatório!")
        input("\nPressione ENTER para voltar...")
        return

    if not validar_cpf(cpf):
        print("Erro: CPF inválido!")
        input("\nPressione ENTER para voltar...")
        return

    if any(normalizar_cpf(a["cpf"]) == cpf for a in alunos):
        print("Erro: CPF já cadastrado!")
        input("\nPressione ENTER para voltar...")
        return

    if salvar_aluno(nome, cpf):
        alunos.append({
            "nome": nome,
            "cpf": cpf
        })

        print("\nAluno cadastrado com sucesso!")
        print("Dados salvos no banco de dados!")
    else:
        print("Erro: CPF já cadastrado!")

    input("\nPressione ENTER para voltar...")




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
    from validacoes import PLANOS_OFICIAIS

    print("\n===== CADASTRO DE PLANOS =====")

    opcoes = list(PLANOS_OFICIAIS.values())

    for i, plano in enumerate(opcoes, start=1):
        print(f"{i} - {plano['nome']}")

    print("0 - Voltar")

    escolha = input("\nEscolha o plano: ").strip()

    if escolha == "0":
        return

    if escolha not in ("1", "2", "3"):
        print("Erro: Opção inválida!")
        input("\nPressione ENTER para voltar...")
        return

    plano = opcoes[int(escolha) - 1].copy()

    if salvar_plano(plano):
        planos[:] = listar_planos()
        print("\nPlano cadastrado com sucesso!")

    else:
        print("\nErro: Plano já cadastrado!")

    input("\nPressione ENTER para voltar...")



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


def matricular_aluno(alunos, planos, matriculas):
    print("\n--- MATRÍCULA DE ALUNO ---")

    if not alunos:
        print("Nenhum aluno cadastrado!")
        return

    if not planos:
        print("Nenhum plano cadastrado!")
        return

    cpf = normalizar_cpf(input("Digite o CPF do aluno: "))

    aluno = next(
        (a for a in alunos if a["cpf"] == cpf),
        None
    )

    if aluno is None:
        print("Erro: Aluno não encontrado!")
        return

    for matricula in matriculas:
        if matricula["cpf"] == cpf:
            print("Erro: Aluno já possui matrícula!")
            return

    print("\nAluno:", aluno["nome"])
    print("\n--- PLANOS DISPONÍVEIS ---")

    for i, plano in enumerate(planos, 1):
        print(f"{i} - {plano['nome']} - R$ {plano['valor_final']:.2f}")

    try:
        escolha = int(input("Escolha o plano: "))

        if escolha < 1 or escolha > len(planos):
            print("Erro: Plano inválido!")
            return

    except ValueError:
        print("Erro: Digite um número válido!")
        return

    plano = planos[escolha - 1]

    matricula = {
        "aluno": aluno["nome"],
        "cpf": cpf,
        "plano": plano["nome"],
        "valor": plano["valor_final"],
        "status": "Ativa",
        "pagamento": "Pendente"
    }

    if salvar_matricula(matricula):
        matriculas[:] = listar_matriculas()

        print("\nMatrícula realizada com sucesso!")
        print("Matrícula salva no banco de dados!")
        print("Aluno:", aluno["nome"])
        print("Plano:", plano["nome"])
        print(f"Valor: R$ {plano['valor_final']:.2f}")

    else:
        print("Erro ao salvar matrícula!")

    input("\nPressione ENTER para voltar ao menu...")



def registrar_frequencia(matriculas, planos):
    from datetime import date

    print("\n--- REGISTRO DE FREQUÊNCIA ---")

    cpf = normalizar_cpf(input("Digite o CPF do aluno: "))

    matricula = next(
        (m for m in matriculas if m["cpf"] == cpf),
        None
    )

    if matricula is None:
        print("Erro: Matrícula não encontrada!")
        input("\nPressione ENTER para voltar...")
        return

    if matricula["status"] != "Ativa":
        print("Erro: Matrícula não está ativa!")
        input("\nPressione ENTER para voltar...")
        return

    if matricula["pagamento"] != "Pago":
        print("Erro: Pagamento pendente!")
        input("\nPressione ENTER para voltar...")
        return

    plano = next(
        (p for p in planos if p["nome"] == matricula["plano"]),
        None
    )

    if plano is None:
        print("Erro: Plano não encontrado!")
        input("\nPressione ENTER para voltar...")
        return

    ano, numero_semana, _ = date.today().isocalendar()
    semana = f"{ano}-{numero_semana:02d}"

    if matricula.get("semana") != semana:
        frequencia = 0
    else:
        frequencia = matricula.get("frequencia", 0) or 0

    limite = plano["limite"]

    if frequencia >= limite:
        print("Erro: Limite semanal de aulas atingido!")
        input("\nPressione ENTER para voltar...")
        return

    nova_frequencia = frequencia + 1

    if salvar_frequencia(cpf, semana, nova_frequencia):
        matricula["semana"] = semana
        matricula["frequencia"] = nova_frequencia

        print("\nFrequência registrada com sucesso!")
        print("Aluno:", matricula["aluno"])
        print("Plano:", matricula["plano"])
        print("Aulas realizadas:", nova_frequencia)
        print("Limite semanal:", limite)
        print("Aulas restantes:", limite - nova_frequencia)
        print("Frequência salva no banco de dados!")
    else:
        print("Erro ao salvar frequência!")

    input("\nPressione ENTER para voltar...")


def consultar_frequencia(matriculas, planos):
    from datetime import date

    print("\n--- CONSULTA DE FREQUÊNCIA ---")

    if not matriculas:
        print("Nenhuma matrícula cadastrada!")

    else:
        
        ano, numero_semana, _ = date.today().isocalendar()
        semana = f"{ano}-{numero_semana:02d}"


        for matricula in matriculas:

            plano = next(
                (p for p in planos
                 if p["nome"] == matricula["plano"]),
                None
            )

            frequencia = 0

            if matricula.get("semana") == semana:
                frequencia = matricula.get("frequencia", 0)

            print("\nAluno:", matricula["aluno"])
            print("Plano:", matricula["plano"])
            print("Status:", matricula["status"])
            print("Aulas realizadas:", frequencia)

            if plano:
                print("Limite semanal:", plano["limite"])
                print("Aulas restantes:", plano["limite"] - frequencia)

            print("-----------------------------")

    input("\nPressione ENTER para voltar ao menu...")



def registrar_pagamento(matriculas):
    print("\n--- REGISTRO DE PAGAMENTO ---")

    if not matriculas:
        print("Nenhuma matricula cadastrada!")
        input("\nPressione ENTER para voltar...")
        return

    cpf = normalizar_cpf(input("Digite o CPF do aluno: "))

    matricula = next(
        (m for m in matriculas if m["cpf"] == cpf),
        None
    )

    if matricula is None:
        print("Matricula nao encontrada!")
        input("\nPressione ENTER para voltar...")
        return

    print("Aluno:", matricula["aluno"])
    print("Plano:", matricula["plano"])
    print(f"Valor: R$ {matricula['valor']:.2f}")

    if matricula.get("pagamento") == "Pago":
        print("Pagamento ja registrado!")
        input("\nPressione ENTER para voltar...")
        return

    confirmar = input("Confirmar pagamento? (S/N): ").strip().upper()

    if confirmar == "S":
        if salvar_pagamento(cpf):
            matriculas[:] = listar_matriculas()
            print("Pagamento registrado com sucesso!")
            print("Pagamento salvo no banco de dados!")
        else:
            print("Erro ao salvar pagamento!")
    else:
        print("Pagamento cancelado!")

    input("\nPressione ENTER para voltar...")



def trancar_matricula(matriculas):
    from datetime import date, timedelta

    print("\n--- TRANCAMENTO DE MATRICULA ---")

    if not matriculas:
        print("Nenhuma matricula cadastrada!")
        input("\nPressione ENTER para voltar...")
        return

    cpf = normalizar_cpf(input("Digite o CPF do aluno: "))

    matricula = next(
        (m for m in matriculas if m["cpf"] == cpf),
        None
    )

    if matricula is None:
        print("Matricula nao encontrada!")
        input("\nPressione ENTER para voltar...")
        return

    if matricula["status"] == "Trancada":
        print("Esta matricula ja esta trancada!")
        input("\nPressione ENTER para voltar...")
        return

    hoje = date.today()
    ultimo = matricula.get("ultimo_trancamento")

    
    if not pode_trancar(ultimo, hoje):
        print("Permitido apenas um trancamento a cada 12 meses!")
        input("\nPressione ENTER para voltar...")
        return


    try:
        dias = int(input("Quantidade de dias (7 a 30): "))
    except ValueError:
        print("Digite um numero inteiro valido!")
        input("\nPressione ENTER para voltar...")
        return

    if dias < 7 or dias > 30:
        print("O trancamento deve ser entre 7 e 30 dias!")
        input("\nPressione ENTER para voltar...")
        return

    inicio = hoje.isoformat()
    fim = (hoje + timedelta(days=dias)).isoformat()

    if salvar_trancamento(cpf, dias, inicio, fim):
        matricula["status"] = "Trancada"
        matricula["dias_trancamento"] = dias
        matricula["ultimo_trancamento"] = inicio
        matricula["fim_trancamento"] = fim

        print("\nMatricula trancada com sucesso!")
        print("Aluno:", matricula["aluno"])
        print("Dias de trancamento:", dias)
        print("Data de inicio:", inicio)
        print("Data de retorno:", fim)
        print("Trancamento salvo no banco de dados!")
    else:
        print("Erro ao salvar trancamento!")

    input("\nPressione ENTER para voltar...")



def consultar_matriculas(matriculas):
    from datetime import date

    print("\n===== CONSULTA DE MATRÍCULAS =====")

    if not matriculas:
        print("Nenhuma matrícula cadastrada!")
        input("\nPressione ENTER para voltar...")
        return

    ano, numero_semana, _ = date.today().isocalendar()
    semana = f"{ano}-{numero_semana:02d}"

    for matricula in matriculas:
        print("\n" + "-" * 45)

        print("ID da matrícula:", matricula["id"])
        print("Aluno:", matricula["aluno"])
        print("CPF:", matricula["cpf"])
        print("Plano:", matricula["plano"])
        print(f"Valor: R$ {matricula['valor']:.2f}")
        print("Status:", matricula["status"])
        
        vencimento = matricula.get("data_vencimento")
        situacao = matricula["pagamento"]

        if situacao == "Pendente" and vencimento:
            if date.fromisoformat(vencimento) < date.today():
                situacao = "Vencido"

        print("Pagamento:", situacao)


        print("Data do pagamento:",
              matricula.get("data_pagamento") or "Não informada")

        print("Próximo vencimento:",
              matricula.get("data_vencimento") or "Não definido")


        if matricula["status"] == "Trancada":
            print("Dias de trancamento:",
                  matricula["dias_trancamento"])
            print("Data de início:",
                  matricula["ultimo_trancamento"])
            print("Data de retorno:",
                  matricula["fim_trancamento"])

        if matricula.get("semana") == semana:
            frequencia = matricula.get("frequencia", 0) or 0
        else:
            frequencia = 0

        print("Aulas realizadas nesta semana:", frequencia)

    print("\n" + "-" * 45)
    print("Total de matrículas:", len(matriculas))

    input("\nPressione ENTER para voltar...")


def cadastrar_novo_usuario(usuario):
    from banco import cadastrar_usuario
    from validacoes import validar_senha
    from getpass import getpass

    if usuario["perfil"] != "Administrador":
        print("Acesso negado!")
        return

    print("\n===== CADASTRO DE USUÁRIOS =====")

    nome = input("Nome completo: ").strip()
    login = input("Login: ").strip().lower()

    print("\n1 - Administrador")
    print("2 - Atendente")
    print("3 - Aluno")
    print("0 - Voltar")

    escolha = input("Escolha o perfil: ").strip()

    if escolha == "0":
        return

    perfis = {
        "1": "Administrador",
        "2": "Atendente",
        "3": "Aluno"
    }

    if escolha not in perfis:
        print("Erro: Perfil inválido!")
        input("\nPressione ENTER para voltar...")
        return

    perfil = perfis[escolha]
    cpf = None

    if perfil == "Aluno":
        cpf = normalizar_cpf(
            input("CPF do aluno: ")
        )

    senha = getpass("Digite a senha: ")
    confirmar = getpass("Confirme a senha: ")

    if senha != confirmar:
        print("Erro: As senhas não coincidem!")
    elif not validar_senha(senha):
        print("Erro: Senha fora dos requisitos!")
    elif cadastrar_usuario(nome, login, senha, perfil, cpf):
        print("\nUsuário cadastrado com sucesso!")
        print("Nome:", nome)
        print("Login:", login)
        print("Perfil:", perfil)
    else:
        print("Erro: Dados inválidos ou usuário já cadastrado!")

    input("\nPressione ENTER para voltar...")



def consultar_minha_matricula(usuario, matriculas):
    if usuario["perfil"] != "Aluno":
        print("Acesso negado!")
        return

    cpf = usuario["cpf"]

    minhas_matriculas = [
        m for m in matriculas
        if m["cpf"] == cpf
    ]

    consultar_matriculas(minhas_matriculas)



def tela_login():
    from getpass import getpass
    from banco import autenticar_usuario

    print("\n====================================")
    print("     ACADEMIA FINIZOLA FITNESS")
    print("          ACESSO AO SISTEMA")
    print("====================================")

    for tentativa in range(3):
        login = input("\nLogin: ").strip()
        senha = getpass("Senha: ")

        usuario = autenticar_usuario(login, senha)

        if usuario is not None:
            print("\nLogin realizado com sucesso!")
            print("Bem-vindo(a),", usuario["nome"])
            print("Perfil:", usuario["perfil"])
            return usuario

        print("\nErro: Login ou senha incorretos!")
        print("Tentativas restantes:", 2 - tentativa)

    print("\nLimite de tentativas atingido!")
    return None




def main():
    from banco import criar_tabela_usuarios

    criar_banco()
    criar_tabela_matriculas()
    cadastrar_planos_oficiais()
    criar_tabela_usuarios()

    usuario = tela_login()

    if usuario is None:
        return


    alunos = listar_alunos()
    planos = listar_planos()
    matriculas = listar_matriculas()


    
    while True:
        quantidade = reativar_matriculas()
        vencidos = atualizar_pagamentos_vencidos()

        if quantidade > 0 or vencidos > 0:
            matriculas[:] = listar_matriculas()

        if quantidade > 0:
            print(f"\n{quantidade} matricula(s) reativada(s) automaticamente!")

        if vencidos > 0:
            print(f"\n{vencidos} pagamento(s) vencido(s) identificado(s)!")

        exibir_menu()



        opcao = input("Escolha uma opção: ").strip()


        if not verificar_permissao(usuario["perfil"], opcao):
            print("\nAcesso negado! Opção não autorizada ou inválida.")
            input("\nPressione ENTER para voltar...")
            continue


        if opcao == "1":
            cadastrar_aluno(alunos)

        elif opcao == "2":
            consultar_alunos(alunos)

        elif opcao == "3":
            cadastrar_plano(planos)

        elif opcao == "4":
            consultar_planos(planos)

        elif opcao == "5":
            matricular_aluno(alunos, planos, matriculas)

        elif opcao == "6":
            consultar_matriculas(matriculas)

        elif opcao == "7":
            registrar_pagamento(matriculas)

        elif opcao == "8":
            trancar_matricula(matriculas)

        elif opcao == "9":
            registrar_frequencia(matriculas, planos)

        elif opcao == "10":
            consultar_frequencia(matriculas, planos)

        
        elif opcao == "11":
            print("Encerrando o sistema...")
            break

        elif opcao == "12":
            cadastrar_novo_usuario(usuario)

        elif opcao == "13":
            consultar_minha_matricula(usuario, matriculas)

        else:
            print("Opção inválida! Tente novamente.")




if __name__ == "__main__":
    main()
