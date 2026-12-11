"""Tests : lancer « python tests.py ». À compléter avec VOS propres tests (au moins un par classe)."""
from guerrier import Guerrier
from magicien import Magicien
from archer import Archer
from labyrinthe import Labyrinthe, MUR, VIDE
from monstre import Monstre

print("avec Conan")
conan = Guerrier("Conan", 40, 6)
conan.subir_degats(5)
if conan.get_pv() != 37 :       # l'armure a absorbé 2 dégâts
    print("KO")
conan.subir_degats(1)
if conan.get_pv() != 37 :       # l'armure a tout absorbé 
    print("KO")
conan.subir_degats(100)
if conan.get_pv() != 0 :        # pas de PV négatifs
    print("KO")
if conan.attaquer() != 6 :
    print("KO")

print("avec Merlin")
merlin = Magicien("Merlin", 30, 12)
if merlin.attaquer() != 12:
    print("KO")
if merlin.attaquer() != 2:     # plus assez de mana : coup de bâton
    print("KO")
merlin.boire_potion()
if merlin.get_mana() != 12:
    print("KO")

# À COMPLÉTER : des tests pour Archer, Monstre, Labyrinthe...
print("avec Isidor")
isidor = Archer("Isidor", 35, 8, 30)
isidor.subir_degats(100)
if isidor.get_pv() != 0 :        # pas de PV négatifs
    print("KO")
if isidor.attaquer() != 6 :
    print("KO")

print("avec Godfrey")
godfrey = Monstre("Godfrey", 45,2,8)
if godfrey.attaquer() < 2 and godfrey.attaquer() > 8:
    print("Dingue !)")


labyrinthe = Labyrinthe("niveaux/niveau1.txt")
assert labyrinthe.get_depart() == (1, 1)
assert labyrinthe.get_case(1, 1) == VIDE
assert labyrinthe.get_case(1, 2) == MUR
print("Tests du labyrinthe réussis")


# Jalon 2 : enlever les # devant les lignes suivantes
# print("Jalon 2")
# from labyrinthe import Labyrinthe
# from agent import Agent
# agent = Agent(Guerrier("Agent", 40, 6), Labyrinthe("niveaux/niveau2.txt"))
# if agent.pertes_au_pire("D") != 35:
#     print("KO")
# sortie = agent.chercher_sortie(agent.construire_arbre())
# if sortie is None or sortie.profondeur() != 20:   # la sortie est à 20 pas de la racine
#     print("KO")
# if len(agent.plus_court_chemin()) - 1 != 20:      # 20 pas
#     print("KO")
from labyrinthe import Labyrinthe, MUR, VIDE



print("Fin des tests. Se sont-ils tous bien passés ???")
