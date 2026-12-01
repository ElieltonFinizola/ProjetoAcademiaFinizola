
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


