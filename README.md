# Pipeline ETL de E-commerce: Fake Store API

Neste projeto desenvolvi um pipeline de dados completo (Extração, Transformação e Carga) consumindo dados de uma API de e-commerce. O objetivo principal foi aplicar conceitos de Programação Orientada a Objetos (POO) e Modelagem Relacional em um ambiente de Engenharia de Dados.

## Arquitetura do Projeto

O projeto segue uma arquitetura modular para garantir a escalabilidade e a manutenção do código:

- Extract: Consumo da FakeStoreAPI utilizando a biblioteca Requests.

- Transform: Tratamento de dados com Pandas, incluindo normalização de JSONs e achatamento de listas.

- Load: Carga dos dados tratados em um banco de dados SQLite utilizando o ORM SQLAlchemy.

## Tecnologias e Ferramentas

- **Linguagem**: Python.

- **Manipulação de Dados**: Pandas.

- **Banco de Dados**: SQLite.

- **ORM**: SQLAlchemy.

- **Versionamento**: Git.

## Desafios Técnicos Resolvidos
1. Normalização de Dados (Data Flattening)
A API fornecia nomes e endereços de usuários em dicionários aninhados. Utilizeis o método ``pd.json_normalize`` para separar essas informações em colunas individuais (city, street, firstname, etc.), facilitando a consulta SQL.

2. Tratamento de Listas no Carrinho (Explode)
Os carrinhos de compras vinham com uma lista de produtos interna. Apliquei o método ``.explode()`` do Pandas para transformar cada item dessa lista em uma linha única, garantindo a integridade referencial no banco de dados.

3. Modelagem Relacional e Integridade
Implementei relacionamentos entre as tabelas usando Chaves Estrangeiras (Foreign Keys) no SQLAlchemy:

   Usuário -> Carrinho: Relação de 1:N com uso de ``relationship`` e ``backref``.

   Carrinho -> Produto: Ligação lógica para identificar quais itens compõem cada transação.

## Estrutura de Pastas
```
PROJETO_ETL_FAKESTORE/

├── extract/            # Módulo de extração de dados (API)
├── transform/          # Módulo de limpeza e transformação (Pandas)
├── load/               # Módulo de carga (SQLAlchemy)
├── database_config.py  # Configuração da conexão com o banco
├── models.py           # Definição das tabelas e relacionamentos
├── main.py             # Orquestrador do pipeline
└── requirements.txt    # Dependências do projeto
```

## Como Executar

1. Clone o repositório:
``` Bash
git clone https://github.com/daviguarisa/projeto-etl-fakestore.git
```

2. Instale as depêndencias:
``` Bash
pip install -r requirements.txt
```

3. Execute o pipeline:
``` Bash
python main.py
```