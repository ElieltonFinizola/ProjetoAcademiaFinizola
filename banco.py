
import sqlite3
from pathlib import Path


def conectar():
    caminho = Path(__file__).parent / "academia.db"
    return sqlite3.connect(caminho)


def criar_banco():
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS alunos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            cpf TEXT UNIQUE NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS planos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT UNIQUE COLLATE NOCASE NOT NULL,
            duracao INTEGER NOT NULL,
            valor REAL NOT NULL,
            desconto REAL NOT NULL,
            valor_final REAL NOT NULL,
            limite INTEGER NOT NULL
        )
    """)





    conexao.commit()
    conexao.close()




def criar_tabela_matriculas():
    conexao = conectar()

    conexao.execute("""
        CREATE TABLE IF NOT EXISTS matriculas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            aluno TEXT NOT NULL,
            cpf TEXT NOT NULL,
            plano TEXT NOT NULL,
            valor REAL NOT NULL,
            status TEXT DEFAULT 'Ativa',
            pagamento TEXT DEFAULT 'Pendente',
            dias_trancamento INTEGER DEFAULT 0,
            ultimo_trancamento TEXT,
            fim_trancamento TEXT,
            semana TEXT,
            frequencia INTEGER DEFAULT 0,
            data_vencimento TEXT,
            data_pagamento TEXT,
            FOREIGN KEY (cpf) REFERENCES alunos(cpf),
            FOREIGN KEY (plano) REFERENCES planos(nome)
        )
    """)

    colunas = [
        coluna[1] for coluna in
        conexao.execute("PRAGMA table_info(matriculas)")
    ]

    if "data_vencimento" not in colunas:
        conexao.execute("""
            ALTER TABLE matriculas
            ADD COLUMN data_vencimento TEXT
        """)

    if "data_pagamento" not in colunas:
        conexao.execute("""
            ALTER TABLE matriculas
            ADD COLUMN data_pagamento TEXT
        """)

    conexao.execute("""
        CREATE UNIQUE INDEX IF NOT EXISTS idx_matriculas_cpf
        ON matriculas(cpf)
    """)

    conexao.commit()
    conexao.close()




def salvar_matricula(matricula):
    from datetime import date

    conexao = conectar()
    conexao.execute("PRAGMA foreign_keys = ON")

    data_vencimento = date.today().isoformat()

    try:
        conexao.execute("""
            INSERT INTO matriculas
            (aluno, cpf, plano, valor, status, data_vencimento)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            matricula["aluno"],
            matricula["cpf"],
            matricula["plano"],
            matricula["valor"],
            matricula["status"],
            data_vencimento
        ))

        conexao.commit()
        return True

    except sqlite3.IntegrityError:
        return False

    finally:
        conexao.close()


def atualizar_pagamentos_vencidos():
    from datetime import date

    conexao = conectar()
    hoje = date.today().isoformat()

    try:
        cursor = conexao.execute("""
            UPDATE matriculas
            SET pagamento = 'Pendente'
            WHERE pagamento = 'Pago'
            AND data_vencimento IS NOT NULL
            AND data_vencimento < ?
        """, (hoje,))

        conexao.commit()
        return cursor.rowcount

    finally:
        conexao.close()




def salvar_pagamento(cpf):
    from datetime import date
    from validacoes import calcular_vencimento

    conexao = conectar()
    hoje = date.today()

    try:
        registro = conexao.execute("""
            SELECT planos.duracao, matriculas.data_vencimento
            FROM matriculas
            JOIN planos ON matriculas.plano = planos.nome
            WHERE matriculas.cpf = ?
        """, (cpf,)).fetchone()

        if registro is None:
            return False

        duracao = registro[0]
        data_base = hoje

        if registro[1]:
            vencimento_atual = date.fromisoformat(registro[1])
            data_base = max(hoje, vencimento_atual)

        proximo_vencimento = calcular_vencimento(
            data_base, duracao
        )

        cursor = conexao.execute("""
            UPDATE matriculas
            SET pagamento = 'Pago',
                data_pagamento = ?,
                data_vencimento = ?
            WHERE cpf = ?
        """, (
            hoje.isoformat(),
            proximo_vencimento.isoformat(),
            cpf
        ))

        conexao.commit()
        return cursor.rowcount > 0

    finally:
        conexao.close()




def salvar_trancamento(cpf, dias, inicio, fim):
    conexao = conectar()

    try:
        cursor = conexao.execute("""
            UPDATE matriculas
            SET status = 'Trancada',
                dias_trancamento = ?,
                ultimo_trancamento = ?,
                fim_trancamento = ?
            WHERE cpf = ?
        """, (dias, inicio, fim, cpf))

        conexao.commit()
        return cursor.rowcount > 0

    finally:
        conexao.close()



def reativar_matriculas():
    from datetime import date

    conexao = conectar()
    hoje = date.today().isoformat()

    try:
        cursor = conexao.execute("""
            UPDATE matriculas
            SET status = 'Ativa'
            WHERE status = 'Trancada'
            AND fim_trancamento IS NOT NULL
            AND fim_trancamento <= ?
        """, (hoje,))

        conexao.commit()
        return cursor.rowcount

    finally:
        conexao.close()



def salvar_frequencia(cpf, semana, frequencia):
    conexao = conectar()

    try:
        cursor = conexao.execute("""
            UPDATE matriculas
            SET semana = ?,
                frequencia = ?
            WHERE cpf = ?
        """, (semana, frequencia, cpf))

        conexao.commit()
        return cursor.rowcount > 0

    finally:
        conexao.close()


def listar_matriculas():
    conexao = conectar()
    conexao.row_factory = sqlite3.Row

    registros = conexao.execute(
        "SELECT * FROM matriculas ORDER BY aluno"
    ).fetchall()

    resultado = [dict(registro) for registro in registros]

    conexao.close()
    return resultado




def salvar_aluno(nome, cpf):
    conexao = conectar()

    try:
        conexao.execute(
            "INSERT INTO alunos (nome, cpf) VALUES (?, ?)",
            (nome, cpf)
        )
        conexao.commit()
        return True

    except sqlite3.IntegrityError:
        return False

    finally:
        conexao.close()


def listar_alunos():
    conexao = conectar()
    conexao.row_factory = sqlite3.Row

    alunos = conexao.execute(
        "SELECT nome, cpf FROM alunos ORDER BY nome"
    ).fetchall()

    resultado = [dict(aluno) for aluno in alunos]

    conexao.close()
    return resultado



def salvar_plano(plano):
    from validacoes import PLANOS_OFICIAIS

    if plano not in PLANOS_OFICIAIS.values():
        return False

    conexao = conectar()

    try:
        conexao.execute("""
            INSERT INTO planos
            (nome, duracao, valor, desconto, valor_final, limite)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            plano["nome"],
            plano["duracao"],
            plano["valor"],
            plano["desconto"],
            plano["valor_final"],
            plano["limite"]
        ))

        conexao.commit()
        return True

    except sqlite3.IntegrityError:
        return False

    finally:
        conexao.close()



def cadastrar_planos_oficiais():
    from validacoes import PLANOS_OFICIAIS

    for plano in PLANOS_OFICIAIS.values():
        salvar_plano(plano)



def listar_planos():
    conexao = conectar()
    conexao.row_factory = sqlite3.Row

    planos = conexao.execute("""
        SELECT nome, duracao, valor, desconto,
               valor_final, limite
        FROM planos
        ORDER BY nome
    """).fetchall()

    resultado = [dict(plano) for plano in planos]

    conexao.close()
    return resultado


def criar_tabela_usuarios():
    conexao = conectar()

    conexao.execute("""
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            login TEXT UNIQUE NOT NULL,
            senha_hash TEXT NOT NULL,
            perfil TEXT NOT NULL CHECK (
                perfil IN ('Administrador', 'Atendente', 'Aluno')
            ),
            cpf TEXT UNIQUE,
            ativo INTEGER NOT NULL DEFAULT 1,
            FOREIGN KEY (cpf) REFERENCES alunos(cpf)
        )
    """)

    conexao.commit()
    conexao.close()


def cadastrar_usuario(nome, login, senha, perfil, cpf=None):
    from validacoes import validar_senha, gerar_hash_senha

    nome = nome.strip()
    login = login.strip().lower()

    if not nome or not login:
        return False

    if not validar_senha(senha):
        return False

    if perfil not in ("Administrador", "Atendente", "Aluno"):
        return False

    if perfil == "Aluno" and not cpf:
        return False

    if perfil != "Aluno":
        cpf = None

    senha_hash = gerar_hash_senha(senha)

    conexao = conectar()
    conexao.execute("PRAGMA foreign_keys = ON")

    try:
        conexao.execute("""
            INSERT INTO usuarios
            (nome, login, senha_hash, perfil, cpf)
            VALUES (?, ?, ?, ?, ?)
        """, (nome, login, senha_hash, perfil, cpf))

        conexao.commit()
        return True

    except sqlite3.IntegrityError:
        return False

    finally:
        conexao.close()


def autenticar_usuario(login, senha):
    from validacoes import verificar_senha

    login = login.strip().lower()

    conexao = conectar()
    conexao.row_factory = sqlite3.Row

    try:
        usuario = conexao.execute("""
            SELECT * FROM usuarios
            WHERE login = ? AND ativo = 1
        """, (login,)).fetchone()

        if usuario is None:
            return None

        if not verificar_senha(senha, usuario["senha_hash"]):
            return None

        return {
            "id": usuario["id"],
            "nome": usuario["nome"],
            "login": usuario["login"],
            "perfil": usuario["perfil"],
            "cpf": usuario["cpf"]
        }

    finally:
        conexao.close()




if __name__ == "__main__":
    criar_banco()
    criar_tabela_matriculas()
    print("Banco de dados atualizado com sucesso!")
    print("Tabela de matriculas criada com sucesso!")


