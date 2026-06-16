import pytest
from gilded_rose_completo import GildedRose, Item

def test_atualizar_qualidade():
    # Arrange(prepara)
    itens = [
        Item("Espada normal", validade=10, qualidade=20),
        Item("Aged Brie", validade=2, qualidade=0),
        Item("Espada vencida", validade=0, qualidade=7),
        Item("Sulfuras", validade=0, qualidade=80),
        Item("Sulfuras vencido", validade=-1, qualidade=80),
        Item("Backstage passes", validade=15, qualidade=20),
        Item("Backstage passes", validade=10, qualidade=49),
        Item("Backstage passes", validade=5, qualidade=49),
    ]
    rose = GildedRose(itens)

    # Act (executa)
    rose.atualizar_qualidade()

    #Assert (verifica)
    assert itens[0].validade == 9
    assert itens[0].qualidade == 19
    assert itens[1].validade == 1
    assert itens[1].qualidade == 1
    assert itens[2].validade == -1
    assert itens[2].qualidade == 5
    assert itens[3].validade == 0
    assert itens[3].qualidade == 80
    assert itens[4].validade == -2
    assert itens[4].qualidade == 78
    assert itens[5].validade == 14
    assert itens[5].qualidade == 21
    assert itens[6].validade == 9 
    assert itens[6].qualidade == 50
    assert itens[7].validade == 4
    assert itens[7].qualidade == 50
