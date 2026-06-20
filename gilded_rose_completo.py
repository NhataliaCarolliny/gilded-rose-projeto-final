"""
Projeto Final - Gilded Rose Refactoring Kata (versão completa)

Você é responsável pela manutenção do sistema de uma loja chamada
"Gilded Rose". A loja vende todo tipo de itens, e o sistema precisa
atualizar a qualidade e validade dos itens diariamente.

O dono da loja, Allison, escreveu uma especificação (em REGRAS_DE_NEGOCIO.md)
e um código que funciona, mas é difícil de manter. Allison quer adicionar
um novo tipo de item ("Conjurado"), mas tem medo de quebrar tudo.

Sua missão completa está em INSTRUCOES_PROJETO_FINAL.md.

NÃO modifique a classe Item nem suas propriedades, Allison não tem
permissão (a classe é da empresa Goblin que fornece o pacote).
"""
import logging
logger = logging.getLogger("gildedRose")
logger.setLevel(logging.INFO)
handler = logging.StreamHandler()
handler.setFormatter(logging.Formatter(
    "%(asctime)s [%(levelname)s] %(name)s: %(message)s"
))

logger.addHandler(handler)

class Item:
    def __init__(self, nome: str, validade: int, qualidade: int):
        self.nome = nome
        self.validade = validade
        self.qualidade = qualidade

    def __repr__(self):
        return f"{self.nome}, {self.validade}, {self.qualidade}"


class GildedRose:
    def __init__(self, itens: list[Item]):
        self.itens = itens

    def atualizar_qualidade(self):
        for item in self.itens:
            if item.nome != "Conjurado":
                if item.nome != "Aged Brie" and item.nome != "Backstage passes":
                    if item.qualidade > 0:
                        if item.nome != "Sulfuras":
                            item.qualidade = item.qualidade - 1
                else:
                    if item.qualidade < 50:
                        item.qualidade = item.qualidade + 1
                        if item.nome == "Backstage passes":
                            if item.validade < 11:
                                if item.qualidade < 50:
                                    item.qualidade = item.qualidade + 1
                            if item.validade < 6:
                                if item.qualidade < 50:
                                    item.qualidade = item.qualidade + 1
                if item.nome != "Sulfuras":
                    item.validade = item.validade - 1
                if item.validade < 0:
                    if item.nome != "Aged Brie":
                        if item.nome != "Backstage passes":
                            if item.qualidade > 0:
                                if item.nome != "Sulfuras":
                                    item.qualidade = item.qualidade - 1
                        else:
                            item.qualidade = 0
                    else:
                        if item.qualidade < 50:
                            item.qualidade = item.qualidade + 1
            else:
                item.validade = item.validade - 1
                if item.qualidade > 0 and item.qualidade <= 50:
                    if item.validade > 0:
                        item.qualidade = max(0, item.qualidade - 2)
                    else:
                        item.qualidade = max(0, item.qualidade - 4)
                else:
                    item.qualidade = 0                

# Code Smells
# Magic Number: Número "solto" no código sem explicação, por exemplo "<50", ">0", "<6", "+1"
# Long Parameter List: Função com muitos parâmetros



if __name__ == "__main__":
    itens = [
        Item("Espada normal", validade=10, qualidade=20),
        Item("Aged Brie", validade=2, qualidade=0),
        Item("Espada vencida", validade=0, qualidade=7),
        Item("Sulfuras", validade=0, qualidade=80),
        Item("Sulfuras vencido", validade=-1, qualidade=80),
        Item("Backstage passes", validade=15, qualidade=20),
        Item("Backstage passes", validade=10, qualidade=49),
        Item("Backstage passes", validade=5, qualidade=49),
        Item("Conjurado", validade=-2, qualidade=5)
    ]
    rose = GildedRose(itens)
    logger.info("Dia 0:")
    for item in rose.itens:
        logger.info(f"{item}")
    rose.atualizar_qualidade()
    logger.info("\nDia 1:")
    for item in rose.itens:
        logger.info(f"{item}")
