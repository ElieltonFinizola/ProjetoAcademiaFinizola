
def normalizar_cpf(cpf):
    return cpf.strip().replace(".", "").replace("-", "")


def validar_cpf(cpf):
    cpf = normalizar_cpf(cpf)

    if len(cpf) != 11 or not cpf.isascii() or not cpf.isdigit():
        return False

    if cpf == cpf[0] * 11:
        return False

    for i in range(9, 11):
        soma = sum(
            int(cpf[j]) * (i + 1 - j)
            for j in range(i)
        )

        digito = (soma * 10 % 11) % 10

        if digito != int(cpf[i]):
            return False

    return True


def calcular_vencimento(data_base, meses):
    from datetime import date
    from calendar import monthrange

    mes = data_base.month - 1 + meses
    ano = data_base.year + mes // 12
    mes = mes % 12 + 1

    dia = min(
        data_base.day,
        monthrange(ano, mes)[1]
    )

    return date(ano, mes, dia)


PLANOS_OFICIAIS = {
    "Mensal": {
        "nome": "Plano Mensal",
        "duracao": 1,
        "valor": 100.00,
        "desconto": 0,
        "valor_final": 100.00,
        "limite": 3
    },
    "Trimestral": {
        "nome": "Plano Trimestral",
        "duracao": 3,
        "valor": 300.00,
        "desconto": 10,
        "valor_final": 270.00,
        "limite": 5
    },
    "Semestral": {
        "nome": "Plano Semestral",
        "duracao": 6,
        "valor": 600.00,
        "desconto": 20,
        "valor_final": 480.00,
        "limite": 7
    }
}


def pode_trancar(ultimo_trancamento, hoje):
    from datetime import date

    if not ultimo_trancamento:
        return True

    data_anterior = date.fromisoformat(ultimo_trancamento)
    proxima_data = calcular_vencimento(data_anterior, 12)

    return hoje >= proxima_data


def validar_senha(senha):
    return (
        len(senha) >= 8
        and any(c.isalpha() for c in senha)
        and any(c.isdigit() for c in senha)
    )


def gerar_hash_senha(senha):
    import hashlib
    import secrets

    salt = secrets.token_hex(16)

    senha_hash = hashlib.pbkdf2_hmac(
        "sha256",
        senha.encode(),
        bytes.fromhex(salt),
        600000
    ).hex()

    return f"{salt}:{senha_hash}"


def verificar_senha(senha, hash_salvo):
    import hashlib
    import hmac

    salt, senha_hash = hash_salvo.split(":")

    novo_hash = hashlib.pbkdf2_hmac(
        "sha256",
        senha.encode(),
        bytes.fromhex(salt),
        600000
    ).hex()

    return hmac.compare_digest(novo_hash, senha_hash)


def verificar_permissao(perfil, opcao):
    permissoes = {
        "Administrador": [
            "1", "2", "3", "4", "5", "6",
            "7", "8", "9", "10", "11", "12"
        ],
        "Atendente": [
            "1", "2", "4", "5", "6",
            "7", "8", "9", "10", "11"
        ],
        "Aluno": ["4", "11", "13"]
    }

    return opcao in permissoes.get(perfil, [])


