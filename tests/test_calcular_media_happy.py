import pytest
from boletim.calculos import calcular_media

def test_inteiros():
    assert calcular_media([8, 10]) == 9.0

def test_notas_quebradas():
    assert calcular_media([2.5,5.5,6.9]) == 5.0

def test_varias_notas():
    assert calcular_media([9,10,4,6,7,8]) == 7.3

def test_uma_nota():
    assert calcular_media([10]) == 10

def test_uma_nota_quedrada():
    assert calcular_media([7.5]) == 7.5

    