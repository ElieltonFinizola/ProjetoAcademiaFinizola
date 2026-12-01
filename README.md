
# Academia Finizola Fitness

## Sobre o projeto

Sistema de gerenciamento de academia desenvolvido
em Python, utilizando SQLite como banco de dados.

O projeto tem como objetivo automatizar o cadastro
de alunos, planos, matrículas, pagamentos,
trancamentos e controle de frequência.

## Tecnologias utilizadas

- Python
- SQLite
- Visual Studio Code
- Git
- GitHub

## Histórico de desenvolvimento

Registro retrospectivo das etapas desenvolvidas
antes da configuração do Git.

### Etapa 01 - Estrutura inicial
- Criação da pasta do projeto.
- Criação do arquivo main.py.
- Configuração do ambiente Python.

### Etapa 02 - Menu principal
- Criação do menu interativo.
- Implementação das opções do sistema.
- Tratamento de opções inválidas.

### Etapa 03 - Gerenciamento de alunos
- Cadastro de alunos.
- Consulta de alunos.
- Verificação de CPF duplicado.

### Etapa 04 - Gerenciamento de planos
- Cadastro de planos.
- Consulta de planos.
- Cálculo de descontos.
- Definição de limites de aulas.

### Etapa 05 - Matrículas
- Associação entre alunos e planos.
- Consulta de matrículas.
- Validação dos cadastros existentes.

### Etapa 06 - Pagamentos
- Registro de pagamentos.
- Controle de pagamentos pendentes.
- Verificação de pagamentos duplicados.

### Etapa 07 - Trancamentos
- Trancamento de matrículas.
- Validação do período de 7 a 30 dias.
- Controle do período de trancamento.

### Etapa 08 - Frequência
- Registro de frequência.
- Controle semanal de aulas.
- Verificação dos limites dos planos.

### Etapa 09 - Banco de dados
- Criação do arquivo banco.py.
- Configuração do SQLite.
- Criação das tabelas.
- Persistência dos alunos.
- Persistência dos planos.
- Persistência das matrículas.

### Etapa 10 - Versionamento
- Configuração do Git.
- Criação do arquivo .gitignore.
- Realização do primeiro commit.
- Integração com o GitHub.

## Execução

Requer Python 3.14 (ambiente utilizado pelo estudante). SQLite integra a biblioteca padrão.

Na primeira instalação, crie a conta administrativa pelo terminal, dentro da pasta do projeto:

```bash
python3 -c "from banco import criar_banco, criar_tabela_usuarios, cadastrar_usuario; from getpass import getpass; criar_banco(); criar_tabela_usuarios(); print(cadastrar_usuario('Administrador Geral','admin',getpass('Crie sua senha: '),'Administrador'))"
python3 main.py
```

Use o login `admin` e a senha escolhida. Se já possui uma conta, basta executar `python3 main.py`.

## Testes

```bash
python3 -m pip install pytest
python3 -m pytest test_academia.py -v
```

Resultado da revisão: 32 testes aprovados. O banco de testes é temporário. Não versionar bancos reais nem senhas.

## Escopo acadêmico

Aplicação de terminal com autenticação, permissões, alunos, planos, matrículas, pagamentos, trancamentos e frequência. Os protótipos gráficos e diagramas de classes são modelos conceituais. A documentação descreve também cenários complementares ainda pendentes de verificação específica.
