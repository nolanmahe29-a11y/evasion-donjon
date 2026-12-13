"""Tests : lancer « python tests.py ». À compléter avec VOS propres tests (au moins un par classe)."""
from guerrier import Guerrier
from magicien import Magicien
from archer import Archer
from labyrinthe import Labyrinthe, MUR, VIDE
from monstre import Monstre
from agent import Agent

print("avec Conan")
conan = Guerrier("Conan", 40, 6)
conan.subir_degats(5)
if conan.get_pv() != 37:
    print("KO1")
conan.subir_degats(1)
if conan.get_pv() != 37:
    print("KO2")
conan.subir_degats(100)
if conan.get_pv() != 0:
    print("KO3")
if conan.attaquer() != 6:
    print("KO4")

print("avec Merlin")
merlin = Magicien("Merlin", 30, 12)
if merlin.attaquer() != 12:
    print("KO1")
if merlin.attaquer() != 12:
    print("KO2")
if merlin.attaquer() != 2:
    print("KO3")
merlin.boire_potion()
if merlin.get_mana() != 12:
    print("KO4")

# À COMPLÉTER : des tests pour Archer, Monstre, Labyrinthe...
print("avec Isidor")
isidor = Archer("Isidor", 35, 1.0, 10)
if isidor.attaquer() != 10:
    print("KO Archer attaque")
if isidor.get_fleches() != 9:
    print("KO Archer flèches")
isidor.subir_degats(100)
if isidor.get_pv() != 0:
    print("KO Archer PV")

print("avec Godfrey")
godfrey = Monstre("Godfrey", 45,2,8)
degats_godfrey = godfrey.attaquer()
if degats_godfrey < 2 or degats_godfrey > 8:
    print("KO Monstre")


labyrinthe = Labyrinthe("niveaux/niveau1.txt")
if labyrinthe.get_depart() != (1, 1):
    print("KO Labyrinthe départ")
if labyrinthe.get_case(1, 1) != VIDE:
    print("KO Labyrinthe départ vide")
if labyrinthe.get_case(1, 2) != MUR:
    print("KO Labyrinthe mur")
if labyrinthe.voisins(labyrinthe.get_depart()) != [(2, 1)]:
    print("KO Labyrinthe voisins")
labyrinthe.decrire(labyrinthe.get_depart())  # doit afficher uniquement « sud »
print ("Avec le labyrinthe tout marche bien")


# Jalon 2 : enlever les # devant les lignes suivantes
print("Jalon 2")
agent = Agent(Guerrier("Agent", 40, 6), Labyrinthe("niveaux/niveau2.txt"))
if agent.pertes_au_pire("D") != 35:
    print("KO11")
sortie = agent.chercher_sortie(agent.construire_arbre())
if sortie is None or sortie.profondeur() != 20:
    print("KO12")
if len(agent.plus_court_chemin()) - 1 != 20:
    print("KO13")
chemin_court = agent.plus_court_chemin()
chemin_alternatif = agent.plus_court_chemin(chemin_court[1:-1])
if not chemin_alternatif:
    print("KO14")
else:
    for case in chemin_alternatif[1:-1]:
        if case in chemin_court[1:-1]:
            print("KO15")
            break
if agent.pv_au_pire(chemin_alternatif) <= 0:
    print("KO16")


print("Fin des tests. Se sont-ils tous bien passés ???")
