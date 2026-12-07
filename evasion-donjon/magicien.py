from personnage import Personnage


class Magicien(Personnage):
    """Lance une boule de feu (12 dégâts, coûte 5 de mana). Sans assez de mana : coup de bâton (2 dégâts)."""

    def __init__(self, nom: str, pv: int, mana: int) -> None:
        super().__init__(nom, pv)
        self._mana: int = mana
        self._mana_max: int = mana
        pass

    def get_mana(self) -> int:
        return self._mana

    def attaquer(self) -> int:
        # À COMPLÉTER
        # - si le magicien a au moins 5 de mana : il lance une boule de feu (12 dégâts) et perd 5 de mana
        # - sinon : il n'a pas assez de mana, il fait un coup de bâton (2 dégâts)
        if self._mana >= 5:
            self._mana -= 5
            return 12
        return 2
    

    def boire_potion(self) -> None:
        super().boire_potion()
        self._mana = self._mana_max
        pass

    def __str__(self) -> str:
        return f"{super().__str__()} [{self._mana}/{self._mana_max} mana]"
        pass
