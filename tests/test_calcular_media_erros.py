import pytest
from boletim.calculos import calcular_media

def test_media_com_string():
    with pytest.raises(TypeError, match="A lista de notas deve conter apenas numeros"):
        calcular_media(["A", "B", "C"])

def test_media_com_lista_vazia():
    with pytest.raises(ValueError, match="A lista não pode estar vazia"):
        calcular_media([])

def test_nota_texto():
    with pytest.raises(TypeError, match="As notas devem ser em lista numérica"):
        calcular_media(["OITO"])

def test_string_na_lista():
    with pytest.raises(TypeError, match="A lista deve conter apenas numeros"):
        calcular_media([1, "A", 2])

def test_maior_que_dez():
    with pytest.raises(ValueError, match="Valor invalido, a média deve ser entre 0 e 10"):
        calcular_media([100])

def test_numero_negativo():
    with pytest.raises(ValueError, match="A média não pode ser negativa"):
        calcular_media([-5])
