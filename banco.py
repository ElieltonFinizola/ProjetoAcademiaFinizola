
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
            FOREIGN KEY (cpf) REFERENCES alunos(cpf),
            FOREIGN KEY (plano) REFERENCES planos(nome)
        )
    """)

    conexao.commit()
    conexao.close()


def salvar_matricula(matricula):
    conexao = conectar()
    conexao.execute("PRAGMA foreign_keys = ON")

    try:
        conexao.execute("""
            INSERT INTO matriculas
            (aluno, cpf, plano, valor, status)
            VALUES (?, ?, ?, ?, ?)
        """, (
            matricula["aluno"],
            matricula["cpf"],
            matricula["plano"],
            matricula["valor"],
            matricula["status"]
        ))

        conexao.commit()
        return True

    except sqlite3.IntegrityError:
        return False

    finally:
        conexao.close()



def salvar_pagamento(cpf):
    conexao = conectar()

    try:
        cursor = conexao.execute("""
            UPDATE matriculas
            SET pagamento = 'Pago'
            WHERE cpf = ?
        """, (cpf,))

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


if __name__ == "__main__":
    criar_banco()
    criar_tabela_matriculas()
    print("Banco de dados atualizado com sucesso!")
    print("Tabela de matriculas criada com sucesso!")


