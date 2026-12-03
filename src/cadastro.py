from pessoa import Pessoa
from repositorio_pessoas_memoria import RepositorioPessoasMemoria

class CadastroPessoas:
    def __init__(self, repositorio=None):
        if repositorio is None:
            repositorio = RepositorioPessoasMemoria()
        self.__repositorio = repositorio
                
    def cadastrar(self, nome, idade, email, telefone):
        nova_pessoa = Pessoa(nome, idade, email, telefone)
        return self.__repositorio.cadastrar(nova_pessoa)

    def buscarPorNome(self, nome):
        return self.__repositorio.buscar(nome)

    def listar(self):
        return self.__repositorio.listar()

    def alterar(self, nome, novo_nome, nova_idade, novo_email, novo_telefone):
        pessoa = self.buscarPorNome(nome)
        if pessoa is None:
            return None
        nova_pessoa = Pessoa(novo_nome, nova_idade, novo_email, novo_telefone)
        if self.__repositorio.alterar(nome, nova_pessoa):
            return nova_pessoa
        return None

    def remover(self, nome):
        return self.__repositorio.remover(nome)