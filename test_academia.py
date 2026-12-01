from datetime import date, timedelta
import sqlite3
import pytest
import banco
import main
from validacoes import (validar_cpf, normalizar_cpf, PLANOS_OFICIAIS,
                        calcular_vencimento, pode_trancar, validar_senha, verificar_permissao)

CPF = '12345678909'

@pytest.fixture
def db(tmp_path, monkeypatch):
    def conectar():
        c = sqlite3.connect(tmp_path / 'teste.db')
        c.execute('PRAGMA foreign_keys = ON')
        return c
    monkeypatch.setattr(banco, 'conectar', conectar)
    banco.criar_banco()
    banco.criar_tabela_matriculas()
    banco.criar_tabela_usuarios()
    banco.cadastrar_planos_oficiais()
    return banco

@pytest.fixture
def matricula(db):
    db.salvar_aluno('Aluno Teste', CPF)
    m = dict(aluno='Aluno Teste', cpf=CPF, plano='Plano Mensal', valor=100, status='Ativa')
    assert db.salvar_matricula(m)
    return db.listar_matriculas()

def entradas(monkeypatch, *valores):
    it = iter(valores)
    monkeypatch.setattr('builtins.input', lambda *args: next(it))

@pytest.mark.parametrize('cpf,esperado', [(CPF,True),('123.456.789-09',True),('11111111111',False),('1234567890',False),('12345678900',False),('abcdefghijk',False)])
def test_rn01_cpf(cpf, esperado):
    assert validar_cpf(cpf) == esperado

def test_rn01_duplicado(db):
    assert db.salvar_aluno('Teste', CPF)
    assert not db.salvar_aluno('Outro', CPF)
    assert len(db.listar_alunos()) == 1

@pytest.mark.parametrize('nome,valor,limite', [('Mensal',100,3),('Trimestral',270,5),('Semestral',480,7)])
def test_rn02_planos(nome, valor, limite):
    p = PLANOS_OFICIAIS[nome]
    assert p['valor_final'] == valor == p['valor'] * (1-p['desconto']/100)
    assert p['limite'] == limite

def test_rn02_plano_invalido(db):
    assert not db.salvar_plano(dict(nome='Especial'))

def test_rn03_matricula_duplicada(db, matricula):
    assert not db.salvar_matricula(matricula[0])

def test_rn03_aluno_inexistente(db):
    assert not db.salvar_matricula(dict(aluno='Teste',cpf=CPF,plano='Plano Mensal',valor=100,status='Ativa'))

def test_rn04_pagamento(db, matricula):
    assert db.salvar_pagamento(CPF)
    m = db.listar_matriculas()[0]
    assert m['pagamento'] == 'Pago'
    assert m['data_vencimento'] == calcular_vencimento(date.today(),1).isoformat()

def test_rn04_vencido(db, matricula):
    with db.conectar() as c:
        c.execute("UPDATE matriculas SET pagamento='Pago', data_vencimento=?", ((date.today()-timedelta(days=1)).isoformat(),))
    assert db.atualizar_pagamentos_vencidos() == 1
    assert db.listar_matriculas()[0]['pagamento'] == 'Pendente'

@pytest.mark.parametrize('dias,aceito', [(6,False),(7,True),(30,True),(31,False)])
def test_rn05_limites(db, matricula, monkeypatch, dias, aceito):
    entradas(monkeypatch, CPF, str(dias), '')
    main.trancar_matricula(matricula)
    assert (db.listar_matriculas()[0]['status']=='Trancada') == aceito

@pytest.mark.parametrize('hoje,aceito', [(date(2026,11,30),False),(date(2026,12,1),True)])
def test_rn05_intervalo(hoje,aceito):
    assert pode_trancar('2025-12-01',hoje) == aceito

def test_rn06_limite(db, matricula, monkeypatch):
    db.salvar_pagamento(CPF)
    m = db.listar_matriculas()
    for _ in range(4):
        entradas(monkeypatch, CPF, '')
        main.registrar_frequencia(m, db.listar_planos())
    assert db.listar_matriculas()[0]['frequencia'] == 3

def test_rn06_pendente(db, matricula, monkeypatch):
    entradas(monkeypatch, CPF, '')
    main.registrar_frequencia(matricula, db.listar_planos())
    assert db.listar_matriculas()[0]['frequencia'] == 0

@pytest.mark.parametrize('perfil,opcao,aceito',[('Administrador','12',True),('Atendente','12',False),('Aluno','13',True),('Aluno','6',False)])
def test_rn07_permissoes(perfil,opcao,aceito):
    assert verificar_permissao(perfil,opcao) == aceito

@pytest.mark.parametrize('senha,aceito',[('abc12345',True),('abc1234',False),('abcdefgh',False),('12345678',False)])
def test_rnf_senha(senha,aceito):
    assert validar_senha(senha) == aceito

def test_rnf_autenticacao(db):
    assert db.cadastrar_usuario('Teste','teste','abc12345','Administrador')
    assert db.autenticar_usuario('teste','abc12345')['perfil']=='Administrador'
    assert db.autenticar_usuario('teste','errada') is None
    with db.conectar() as c:
        assert c.execute('SELECT senha_hash FROM usuarios').fetchone()[0] != 'abc12345'
