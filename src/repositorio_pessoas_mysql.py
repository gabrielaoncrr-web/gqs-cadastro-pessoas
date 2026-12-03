"""Módulo de persistência de pessoas utilizando MySQL."""
import mysql.connector
from pessoa import Pessoa
from repositorio_pessoas import RepositorioPessoas


class RepositorioPessoasMySQL(RepositorioPessoas):
    """DAO para manipulação de pessoas em banco MySQL."""

    def __init__(self):
        self.__conexao = mysql.connector.connect(
            host="127.0.0.1",
            port=3307,
            user="root",
            password="root_lab_2026"
        )
        self.__cursor = self.__conexao.cursor()
        self.__cursor.execute("CREATE DATABASE IF NOT EXISTS cadastro")
        self.__conexao.database = "cadastro"
        self.__criar_tabela()

    def __criar_tabela(self):
        sql = (
            "CREATE TABLE IF NOT EXISTS pessoa ("
            "id INT AUTO_INCREMENT PRIMARY KEY, "
            "nome VARCHAR(100) NOT NULL, "
            "idade INT NOT NULL, "
            "email VARCHAR(100) NOT NULL, "
            "telefone VARCHAR(20))"
        )
        self.__cursor.execute(sql)
        self.__conexao.commit()

    def cadastrar(self, pessoa):
        sql = (
            "INSERT INTO pessoa (nome, idade, email, telefone) "
            "VALUES (%s, %s, %s, %s)"
        )
        valores = (
            pessoa.getNome(),
            pessoa.getIdade(),
            pessoa.getEmail(),
            pessoa.getTelefone(),
        )
        self.__cursor.execute(sql, valores)
        self.__conexao.commit()
        return True

    def buscar(self, nome):
        sql = "SELECT nome, idade, email, telefone FROM pessoa WHERE nome = %s"
        self.__cursor.execute(sql, (nome,))
        resultado = self.__cursor.fetchone()
        if resultado:
            return Pessoa(resultado[0], resultado[1], resultado[2], resultado[3])
        return None

    def listar(self):
        sql = "SELECT nome, idade, email, telefone FROM pessoa"
        self.__cursor.execute(sql)
        resultados = self.__cursor.fetchall()
        pessoas = []
        for res in resultados:
            pessoas.append(Pessoa(res[0], res[1], res[2], res[3]))
        return pessoas

    def alterar(self, nome, nova_pessoa):
        sql = (
            "UPDATE pessoa SET nome = %s, idade = %s, email = %s, telefone = %s "
            "WHERE nome = %s"
        )
        valores = (
            nova_pessoa.getNome(),
            nova_pessoa.getIdade(),
            nova_pessoa.getEmail(),
            nova_pessoa.getTelefone(),
            nome,
        )
        self.__cursor.execute(sql, valores)
        self.__conexao.commit()
        return self.__cursor.rowcount > 0

    def remover(self, nome):
        sql = "DELETE FROM pessoa WHERE nome = %s"
        self.__cursor.execute(sql, (nome,))
        self.__conexao.commit()
        return self.__cursor.rowcount > 0
