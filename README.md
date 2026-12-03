# gqs-cadastro-pessoas
Projeto evolutivo de cadastro de pessoas em Python, utilizado na disciplina Gestão da Qualidade de Software para práticas de modularização, qualidade de código e versionamento com Git.

Projeto desenvolvido na disciplina **Gestão da Qualidade de Software**.

O sistema implementa um cadastro simples de pessoas em Python e será utilizado como artefato de estudo e evolução ao longo da disciplina.

## Objetivo

Utilizar um mesmo projeto para aplicar, progressivamente, conceitos e práticas relacionados à qualidade de software.

## Tecnologias

- Python
- Git
- GitHub

## Execução

Execute o programa pelo terminal:

python cadastro.py
## Banco de Dados e Infraestrutura
O sistema possui persistência de dados utilizando **MySQL**, que é configurado e executado através do **Docker Compose**.


## Como rodar os testes
Para executar os testes automatizados, utilize o comando:
`python -m pytest`

## Como subir o banco de dados
O banco MySQL é executado via Docker. Para subir o container, utilize:
`docker compose -f infra/compose.yaml up -d`
## Estrutura de Diretórios
- `src/`: Código-fonte.
- `tests/`: Testes automatizados.
- `infra/`: Configurações de Docker.
Projeto finalizado e pronto para avaliação.