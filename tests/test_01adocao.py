import pytest
from src.adocao import (
    AdocaoDupla,
    AdocaoNormal,
    AdocaoPetIdoso,
    SistemaAdocao,
)


def test_adocao_normal():
    sistema = SistemaAdocao(AdocaoNormal())
    resultado = sistema.realizar_adocao("Thor", "Carlos", True, 50.0)

    assert resultado["valor"] == 50.0
    assert resultado["status"] == "Adotado"


def test_adocao_pet_idoso_gratis():
    sistema = SistemaAdocao(AdocaoPetIdoso())
    resultado = sistema.realizar_adocao("Rex", "Ana", True, 50.0)

    assert resultado["valor"] == 0.0
    assert resultado["status"] == "Adotado"


def test_adocao_dupla_desconto():
    sistema = SistemaAdocao(AdocaoDupla())
    resultado = sistema.realizar_adocao("Luna e Mia", "Mariana", True, 100.0)

    assert resultado["valor"] == 80.0
    assert resultado["status"] == "Adotado"


def test_nao_permite_adotar_pet_sem_vacina():
    sistema = SistemaAdocao(AdocaoNormal())

    with pytest.raises(ValueError, match="vacinado"):
        sistema.realizar_adocao("Bob", "Lucas", False, 50.0)


def test_nao_permite_segunda_adocao_mesmo_pet():
    sistema = SistemaAdocao(AdocaoNormal())
    sistema.realizar_adocao("Thor", "Carlos", True, 50.0)

    with pytest.raises(ValueError, match="já foi adotado"):
        sistema.realizar_adocao("Thor", "Fernanda", True, 50.0)
