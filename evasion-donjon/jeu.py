"""Les règles du jeu, communes au joueur humain (jalon 1) et à l'agent (jalon 2)."""
import time

from personnage import Personnage
from guerrier import Guerrier
from monstre import BESTIAIRE, creer_monstre
from labyrinthe import Labyrinthe, MUR, POTION


def combat(heros: Personnage, monstre: Personnage) -> bool:
    """Combat automatique au tour par tour : le héros frappe, puis le monstre riposte
    s'il est encore vivant, jusqu'à ce que l'un des deux meure. On affiche chaque coup.
    Retourne True si le héros a gagné.
    Pour un Guerrier, affichez le calcul de l'armure, par exemple :
        Gobelin inflige 3 dégâts - 2 bloqués par l'armure = 1 PV perdus -> Conan (39/40 PV)
    (isinstance(heros, Guerrier) dit si le héros est un Guerrier ; get_armure() donne son armure)."""
    print(f"*** {heros} affronte {monstre} ! ***")
    # À COMPLÉTER
    while heros.get_pv() > 0 and monstre.get_pv() > 0: # tant qu'on a les 2 persos vivants
        degats_heros = heros.attaquer()
        monstre.subir_degats(degats_heros) # on inflige des dégats au monstre
        print(f"{heros.get_nom()} inflige {degats_heros} dégâts -> {monstre}")
        if monstre.get_pv() <= 0: # si le monstre est mort
            print(f"{monstre.get_nom()} est vaincu !")
            return True
        degats_monstre = monstre.attaquer() 
        if isinstance(heros, Guerrier): # si le heros = guerrier
            armure = heros.get_armure()
            degats_bloques = min(degats_monstre, armure)
            degats_subis = degats_monstre - degats_bloques
            heros.subir_degats(degats_monstre)
            print(f"{monstre.get_nom()} inflige {degats_monstre} dégâts - {degats_bloques} bloqués par l'armure = {degats_subis} PV perdus -> {heros}")
        else:
            heros.subir_degats(degats_monstre)
            print(f"{monstre.get_nom()} inflige {degats_monstre} dégâts -> {heros}")
    return False



def entrer_case(heros: Personnage, labyrinthe: Labyrinthe, position: tuple[int, int]) -> bool:
    """Le héros veut entrer dans la case `position`. Applique les règles et retourne True
    s'il est entré dans la case :
    - mur : afficher « Aïe, un mur ! », il n'entre pas ;
    - monstre (symbole dans BESTIAIRE => créer le montre) : combat ; s'il gagne, la case est vidée et il entre ;
    - potion : il la boit, la case est vidée, il entre ;
    - sinon (couloir, sortie) : il entre."""
    l, c = position
    case = labyrinthe.get_case(l, c)

    if case == MUR:
        print("aie, un mur !")
        return False
    if case in BESTIAIRE:
        monstre = creer_monstre(case)
        if combat(heros, monstre):
            labyrinthe.vider_case(l, c)
            return True
        else:
            print("GAME OVER !")
            return False
    if case == POTION:
        heros.boire_potion()
        labyrinthe.vider_case(l, c)
        return True
    return True
