import pytest
from calcDesconto import calcDesconto

def test_cliente_idade_negativa_dia_util():
    with pytest.raises(ValueError):
        calcDesconto(True, -1)

def test_cliente_idade_negativa_dia_nao_util():
    with pytest.raises(ValueError):
        calcDesconto(False, -1)

def test_cliente_idade_menor_12_dia_util():
    assert calcDesconto(True, 10) == 20.0

def test_cliente_idade_menor_12_dia_nao_util():
    assert calcDesconto(False, 10) == 30.0

def test_cliente_idade_maior_12_menor_60_dia_util():
    assert calcDesconto(True, 15) == 36.0

def test_cliente_idade_maior_12_menor_60_dia_nao_util():
    assert calcDesconto(False, 15) == 40.0

def test_cliente_idade_60_ou_mais_dia_util():
    assert calcDesconto(True, 60) == 20.0

def test_cliente_idade_60_ou_mais_dia_nao_util():
    assert calcDesconto(False, 60) == 20.0