"""Testes das operações de cadastro."""
from cadastro import CadastroPessoas

def test_cadastrar_pessoa():
    """Confere armazenamento e quantidade."""
    cadastro = CadastroPessoas()
    cadastro.cadastrar("Ana", 20, "ana@example.com", "99999-9999")

    pessoas = cadastro.listar()
    assert len(pessoas) == 1
    assert pessoas[0].getNome() == "Ana"
    assert pessoas[0].getIdade() == 20
    assert pessoas[0].getEmail() == "ana@example.com"

def test_buscar_por_nome():
    """Encontra uma pessoa já cadastrada."""
    cadastro = CadastroPessoas()
    cadastro.cadastrar("Ana", 20, "ana@example.com", "99999-9999")

    encontrada = cadastro.buscarPorNome("Ana")

    assert encontrada is not None
    assert encontrada.getNome() == "Ana"
    assert encontrada.getIdade() == 20
    assert encontrada.getEmail() == "ana@example.com"
    
def test_remover_pessoa():
    """Confere se a pessoa é removida corretamente."""
    from repositorio_pessoas_memoria import RepositorioPessoasMemoria
    from pessoa import Pessoa
    
    repo = RepositorioPessoasMemoria()
    p = Pessoa("Carlos", 40, "carlos@email.com", "12345")
    repo.cadastrar(p)
    
    assert repo.buscar("Carlos") is not None
    repo.remover("Carlos") 
    assert repo.buscar("Carlos") is None